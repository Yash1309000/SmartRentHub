from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import RentalItem
from .models import RentalItem, RentalRequest
from .models import RentalItem, RentalRequest, Review



# HOME PAGE

def home(request):

    query = request.GET.get('q')

    if query:

        items = RentalItem.objects.filter(
            title__icontains=query
        )

    else:

        items = RentalItem.objects.all()

    total_count = RentalItem.objects.count()

    available_count = RentalItem.objects.filter(
        status='Available'
    ).count()

    rented_count = RentalItem.objects.filter(
        status='Rented'
    ).count()

    return render(request, 'home.html', {

        'items': items,

        'total_count': total_count,

        'available_count': available_count,

        'rented_count': rented_count

    })


# LOGIN PAGE

def login_page(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/')

        else:

            return render(request, 'login.html', {
                'error': 'Invalid Username or Password'
            })

    return render(request, 'login.html')


# LOGOUT

def logout_page(request):

    logout(request)

    return redirect('/')


# REGISTER PAGE

def register_page(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():

            return render(request, 'register.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect('/')

    return render(request, 'register.html')


# ADD LISTING

def add_listing(request):

    if request.method == 'POST':

        title = request.POST['title']
        description = request.POST['description']
        price = request.POST['price']
        location = request.POST['location']
        category = request.POST['category']

        image = request.FILES['image']

        RentalItem.objects.create(

            owner=request.user,

            title=title,
            description=description,
            price=price,
            location=location,
            image=image
        )

        return redirect('/')

    return render(request, 'add_listing.html')


# PRODUCT DETAILS

def product_details(request, id):

    item = RentalItem.objects.get(id=id)

    reviews = Review.objects.filter(
        item=item
    ).order_by('-created_at')

    return render(
        request,
        'details.html',
        {
            'item': item,
            'reviews': reviews
        }
    )


# DELETE LISTING

def delete_listing(request, id):

    item = RentalItem.objects.get(id=id)

    if request.user == item.owner or request.user.is_superuser:

        item.delete()

    return redirect('/')


# EDIT LISTING

def edit_listing(request, id):

    item = RentalItem.objects.get(id=id)

    if request.user != item.owner and not request.user.is_superuser:

        return redirect('/')

    if request.method == 'POST':

        item.title = request.POST['title']

        item.description = request.POST['description']

        item.price = request.POST['price']

        item.location = request.POST['location']
        item.category = request.POST['category']

        if 'image' in request.FILES:

            item.image = request.FILES['image']

        item.save()

        return redirect('/')

    return render(request, 'edit_listing.html', {
        'item': item
    })
def dashboard(request):

    if not request.user.is_authenticated:

        return redirect('/login')

    items = RentalItem.objects.filter(
        owner=request.user
    )

    return render(request, 'dashboard.html', {
        'items': items
    })
def toggle_favorite(request, id):

    if not request.user.is_authenticated:

        return redirect('/login')

    item = RentalItem.objects.get(id=id)

    if request.user in item.liked_by.all():

        item.liked_by.remove(request.user)

    else:

        item.liked_by.add(request.user)

    return redirect(f'/details/{id}/')
def favorites(request):

    if not request.user.is_authenticated:

        return redirect('/login')

    items = request.user.favorites.all()

    return render(request, 'favorites.html', {
        'items': items
    })
def rent_now(request, id):

    if not request.user.is_authenticated:
        return redirect('/login')

    item = RentalItem.objects.get(id=id)

    existing_request = RentalRequest.objects.filter(
        item=item,
        requester=request.user
    ).first()

    if existing_request:

        messages.warning(
            request,
            "You have already sent a request for this product."
        )

        return redirect(f'/details/{id}/')

    RentalRequest.objects.create(
        item=item,
        requester=request.user
    )

    messages.success(
        request,
        "Rental request sent successfully."
    )

    return redirect('/my-requests/')
def my_requests(request):

    if not request.user.is_authenticated:
        return redirect('/login')

    requests = RentalRequest.objects.filter(
        requester=request.user
    )

    return render(request, 'my_requests.html', {
        'requests': requests
    })

def owner_requests(request):

    if not request.user.is_authenticated:
        return redirect('/login')

    requests = RentalRequest.objects.filter(
        item__owner=request.user
    ).order_by('-requested_at')

    return render(
        request,
        'owner_requests.html',
        {
            'requests': requests
        }
    )


def approve_request(request, id):

    req = RentalRequest.objects.get(id=id)

    if req.item.owner != request.user:
        return redirect('/')

    req.status = 'Approved'
    req.save()

    # Item ko rented mark karo
    item = req.item
    item.status = 'Rented'
    item.save()

    return redirect('/owner-requests/')


def reject_request(request, id):

    req = RentalRequest.objects.get(id=id)

    if req.item.owner != request.user:
        return redirect('/')

    req.status = 'Rejected'
    req.save()

    return redirect('/owner-requests/')

def cancel_request(request, id):

    if not request.user.is_authenticated:
        return redirect('/login')

    req = RentalRequest.objects.get(
        id=id,
        requester=request.user
    )

    if req.status == 'Pending':
        req.delete()

    return redirect('/my-requests/')

def add_review(request, id):

    if not request.user.is_authenticated:
        return redirect('/login')

    item = RentalItem.objects.get(id=id)

    if request.method == 'POST':

        rating = request.POST['rating']
        comment = request.POST['comment']

        Review.objects.create(
            item=item,
            user=request.user,
            rating=rating,
            comment=comment
        )

    return redirect(f'/details/{id}/')