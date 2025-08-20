from django.shortcuts import render, get_object_or_404
from .models import Ad, Category
def ad_list(request):
    qs = Ad.objects.all().order_by('-created_at')
    q = request.GET.get('q',''); cat = request.GET.get('category',''); mn = request.GET.get('min',''); mx = request.GET.get('max','')
    if q: qs = qs.filter(title__icontains=q)
    if cat: qs = qs.filter(category_id=cat)
    if mn: qs = qs.filter(price__gte=mn)
    if mx: qs = qs.filter(price__lte=mx)
    return render(request,'ads/ad_list.html',{'ads':qs,'categories':Category.objects.all(),'q':q,'category_id':cat,'min_price':mn,'max_price':mx})
def ad_detail(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    return render(request,'ads/ad_detail.html',{'ad':ad})
