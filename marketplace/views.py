from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from .models import Listing, Category, Order, OrderItem
from .forms import ListingForm
from .cart import Cart
from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

class LandingPageView(TemplateView):
    template_name = 'landing_page.html'

class ListingListView(ListView):
    model = Listing
    template_name = 'marketplace/listing_list.html'
    context_object_name = 'listings'
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset().filter(is_active=True)
        query = self.request.GET.get('q')
        category_slug = self.request.GET.get('category')
        sort = self.request.GET.get('sort')

        if query:
            queryset = queryset.filter(Q(title__icontains=query) | Q(description__icontains=query))

        if category_slug:
            category = get_object_or_404(Category, slug=category_slug)
            queryset = queryset.filter(category=category)

        if sort == 'price_asc':
            queryset = queryset.order_by('price')
        elif sort == 'price_desc':
            queryset = queryset.order_by('-price')
        else: # Default sort by newest
            queryset = queryset.order_by('-created_at')

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context

class ListingDetailView(DetailView):
    model = Listing
    template_name = 'marketplace/listing_detail.html'
    context_object_name = 'listing'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

class ListingCreateView(LoginRequiredMixin, CreateView):
    model = Listing
    form_class = ListingForm
    template_name = 'marketplace/listing_form.html'
    success_url = reverse_lazy('accounts:dashboard')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class ListingUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Listing
    form_class = ListingForm
    template_name = 'marketplace/listing_form.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('accounts:dashboard')

    def test_func(self):
        listing = self.get_object()
        return self.request.user == listing.owner

class ListingDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Listing
    template_name = 'marketplace/listing_confirm_delete.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('accounts:dashboard')

    def test_func(self):
        listing = self.get_object()
        return self.request.user == listing.owner

@require_POST
def add_to_cart(request, listing_id):
    cart = Cart(request)
    listing = get_object_or_404(Listing, id=listing_id)
    # For simplicity, we'll just add a quantity of 1
    cart.add(listing=listing, quantity=1, update_quantity=False)
    return redirect('marketplace:cart-detail')

def remove_from_cart(request, listing_id):
    cart = Cart(request)
    listing = get_object_or_404(Listing, id=listing_id)
    cart.remove(listing)
    return redirect('marketplace:cart-detail')

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'marketplace/cart_detail.html', {'cart': cart})

@login_required
def checkout(request):
    cart = Cart(request)
    if request.method == 'POST':
        order = Order.objects.create(buyer=request.user, total_price=cart.get_total_price())
        for item in cart:
            OrderItem.objects.create(order=order, listing=item['listing'],
                                     price_at_purchase=item['price'], quantity=item['quantity'])
        cart.clear()
        return render(request, 'marketplace/checkout_success.html', {'order': order})
    return render(request, 'marketplace/checkout.html', {'cart': cart})
