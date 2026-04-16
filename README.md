# Django Web App vs API Endpoints

This project is a comprehensive Django practice app that explores the differences and best practices between traditional Django web applications and Django REST Framework (DRF) API endpoints. It covers manual serialization, DRF serializers, function-based views, class-based views, viewsets, mixins, pagination, filtering, and more.

## Table of Contents
- [Project Structure](#project-structure)
- [Key Concepts & Learnings](#key-concepts--learnings)
- [App Overview](#app-overview)
  - [Students App](#students-app)
  - [Employees App](#employees-app)
  - [Blogs App](#blogs-app)
- [API Endpoints](#api-endpoints)
- [How to Run](#how-to-run)
- [Useful Code Patterns](#useful-code-patterns)
- [Further Learning](#further-learning)

---

## Project Structure

```
myproject_main/         # Django project settings
students/               # Student model, views, templates
employees/              # Employee model, views, serializers
blogs/                  # Blog and Comment models, views, serializers
api/                    # API endpoints, serializers, filters, pagination
requirements.txt        # Python dependencies
manage.py               # Django management script
db.sqlite3              # SQLite database
```

## Key Concepts & Learnings
- **Manual Serialization**: Using Django's ORM and JsonResponse for basic API responses.
- **DRF Serializers**: Leveraging DRF's serializers for robust, validated data exchange.
- **Views**:
  - Function-Based Views (FBV)
  - Class-Based Views (CBV)
  - Mixins & Generic Views
  - ViewSets & ModelViewSets
- **Pagination**: Custom pagination for large datasets.
- **Filtering**: Using DRF filters and custom filter classes.
- **Search & Ordering**: DRF's SearchFilter and OrderingFilter for flexible queries.
- **Django ORM Patterns**: Maintaining best practices for querying and updating data.

## App Overview

### Students App
- Demonstrates both manual and DRF-based serialization.
- Function-based views for listing, creating, retrieving, updating, and deleting students.
- Example (manual serialization):
  ```python
  def student_list(request):
      student_names = Student.objects.all()
      student_names_list = list(student_names.values())
      return JsonResponse(student_names_list, safe=False)
  ```
- Example (DRF FBV):
  ```python
  @api_view(['GET', 'POST'])
  def studentView(request):
      ...
  ```

### Employees App
- Explores multiple DRF view patterns:
  - APIView (commented for learning)
  - Mixins + GenericAPIView
  - ListCreateAPIView / RetrieveUpdateDestroyAPIView
  - ViewSet & ModelViewSet (active)
- Custom pagination and filtering for employee data.
- Example (ModelViewSet):
  ```python
  class EmployeeViewSet(viewsets.ModelViewSet):
      queryset = Employee.objects.all()
      serializer_class = EmployeeSerializer
      pagination_class = EmployeeCustomPagination
      filterset_class = EmployeeFilter
  ```

### Blogs App
- Uses DRF generic views for blogs and comments.
- Implements search and ordering filters.
- Example:
  ```python
  class BlogsView(generics.ListCreateAPIView):
      queryset = Blog.objects.all()
      serializer_class = BlogSerializer
      filter_backends = [SearchFilter, OrderingFilter]
      search_fields = ['title', 'body']
      ordering_fields = ['id', 'created_at']
  ```

## API Endpoints

- **Students**
  - `/api/students/` : List & create students (GET, POST)
  - `/api/students/<pk>/` : Retrieve, update, delete student (GET, PUT, DELETE)
- **Employees**
  - `/api/employees/` : List, create, update, delete employees (via ModelViewSet)
- **Blogs & Comments**
  - `/api/blogs/` : List & create blogs
  - `/api/blogs/<pk>/` : Retrieve, update, delete blog
  - `/api/comments/` : List & create comments
  - `/api/comments/<pk>/` : Retrieve, update, delete comment

## How to Run

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
2. **Apply migrations**
   ```bash
   python manage.py migrate
   ```
3. **Run the development server**
   ```bash
   python manage.py runserver
   ```
4. **Access the API**
   - Visit `http://127.0.0.1:8000/api/` for browsable API endpoints.

## Useful Code Patterns

- **Manual vs DRF Serialization**: See `api/views.py` for both approaches.
- **Switching between FBV, CBV, Mixins, ViewSets**: Multiple commented examples in `api/views.py`.
- **Custom Pagination & Filtering**: See `api/pagination.py` and `api/filters.py`.
- **Search & Ordering**: Implemented in Blogs API.

## Further Learning
- Explore the commented code in `api/views.py` to see the evolution from basic Django to advanced DRF patterns.
- Try switching between different view types to understand their pros and cons.
- Experiment with custom filters and pagination classes.

---

## Author's Note

This project was a deep dive into Django and DRF, helping me understand:
- The differences between web app and API endpoint development
- How to maintain Django ORM best practices while building APIs
- The power and flexibility of DRF's components
- How to structure scalable, maintainable Django projects

Feel free to use this as a reference or a starting point for your own Django/DRF learning journey!
