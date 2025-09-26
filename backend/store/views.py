from rest_framework import viewsets, permissions , generics, filters
from rest_framework.pagination import PageNumberPagination
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes
from .models import Product, Order, Category
from .serializers import ProductSerializer, OrderSerializer, OrderCreateSerializer, CategorySerializer

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 12
    page_size_query_param = 'page_size'
    max_page_size = 100


@extend_schema_view(
    list=extend_schema(
        summary="List all products",
        description="Retrieve a paginated list of all products. You can filter by category and order by price or name.",
        parameters=[
            OpenApiParameter(
                name='category',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Filter products by category name (case-insensitive)',
                examples=[
                    OpenApiExample('Electronics', value='electronics'),
                    OpenApiExample('Clothing', value='clothing'),
                ]
            ),
            OpenApiParameter(
                name='ordering',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Order results by field. Use "-" prefix for descending order.',
                examples=[
                    OpenApiExample('Price ascending', value='price'),
                    OpenApiExample('Price descending', value='-price'),
                    OpenApiExample('Name ascending', value='name'),
                    OpenApiExample('Name descending', value='-name'),
                ]
            ),
        ],
        tags=['Products']
    ),
    create=extend_schema(
        summary="Create a new product",
        description="Create a new product in the store inventory.",
        tags=['Products']
    ),
    retrieve=extend_schema(
        summary="Get product details",
        description="Retrieve detailed information about a specific product.",
        tags=['Products']
    ),
    update=extend_schema(
        summary="Update product",
        description="Update all fields of a specific product.",
        tags=['Products']
    ),
    partial_update=extend_schema(
        summary="Partially update product",
        description="Update specific fields of a product.",
        tags=['Products']
    ),
    destroy=extend_schema(
        summary="Delete product",
        description="Remove a product from the store inventory.",
        tags=['Products']
    ),
)
class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing products in the store.
    
    Provides CRUD operations for products with filtering and ordering capabilities.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['price', 'name']
    ordering = ['name']

    def get_queryset(self):
        qs = super().get_queryset()
        category = self.request.query_params.get('category')
        if category:
            qs = qs.filter(category__name__iexact=category)
        return qs

@extend_schema_view(
    list=extend_schema(
        summary="List user orders",
        description="Retrieve all orders for the authenticated user.",
        tags=['Orders']
    ),
    create=extend_schema(
        summary="Create a new order",
        description="Create a new order with items for the authenticated user.",
        tags=['Orders']
    ),
    retrieve=extend_schema(
        summary="Get order details",
        description="Retrieve detailed information about a specific order.",
        tags=['Orders']
    ),
    update=extend_schema(
        summary="Update order",
        description="Update an existing order.",
        tags=['Orders']
    ),
    partial_update=extend_schema(
        summary="Partially update order",
        description="Update specific fields of an order.",
        tags=['Orders']
    ),
    destroy=extend_schema(
        summary="Delete order",
        description="Cancel/delete an order.",
        tags=['Orders']
    ),
)
class OrderViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing orders.
    
    Provides CRUD operations for orders. No authentication required.
    """
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.AllowAny]  # no authentication required


@extend_schema(
    summary="Create a new order",
    description="Create a new order with items. The order will be automatically associated with the authenticated user.",
    tags=['Orders'],
    examples=[
        OpenApiExample(
            'Sample Order',
            value={
                "address": "123 Main Street, City, State 12345",
                "items": [
                    {"product": 1, "quantity": 2},
                    {"product": 3, "quantity": 1}
                ]
            }
        )
    ]
)
class OrderCreateView(generics.CreateAPIView):
    """
    Create a new order without authentication.
    
    Orders can be created without user authentication.
    """
    serializer_class = OrderSerializer
    permission_classes = [permissions.AllowAny]  # no authentication required

    def get_serializer_context(self):
        # ensures request is in serializer.context so we can get request.user
        context = super().get_serializer_context()
        context.update({'request': self.request})
        return context


@extend_schema_view(
    list=extend_schema(
        summary="List all categories",
        description="Retrieve a list of all product categories.",
        tags=['Categories']
    ),
    create=extend_schema(
        summary="Create a new category",
        description="Create a new product category.",
        tags=['Categories']
    ),
    retrieve=extend_schema(
        summary="Get category details",
        description="Retrieve detailed information about a specific category.",
        tags=['Categories']
    ),
    update=extend_schema(
        summary="Update category",
        description="Update a product category.",
        tags=['Categories']
    ),
    partial_update=extend_schema(
        summary="Partially update category",
        description="Update specific fields of a category.",
        tags=['Categories']
    ),
    destroy=extend_schema(
        summary="Delete category",
        description="Remove a category from the system.",
        tags=['Categories']
    ),
)
class CategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing product categories.
    
    Provides CRUD operations for categories. No authentication required.
    """
    queryset = Category.objects.all().order_by('name')
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]