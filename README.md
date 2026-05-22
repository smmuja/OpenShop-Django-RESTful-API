# OpenShop Django RESTful API

A learning project to explore Django REST Framework.

![Product List](docs/preview.png)

## Run Locally

**Activate virtual environment**

```bash
pipenv shell
```

**Install dependencies**

```bash
pipenv install
```

**Make migrations**

```bash
python manage.py makemigrations
```

**Run migrations**

```bash
python manage.py migrate
```

**Start development server**

```bash
python manage.py runserver
```

**Flush database**

```bash
python manage.py flush
```

## Endpoints

| Method   | Endpoint              | Description          |
| -------- | --------------------- | -------------------- |
| `POST`   | `/products`           | Create a new product |
| `GET`    | `/products`           | Get all products     |
| `GET`    | `/products/:id`       | Get product by ID    |
| `PUT`    | `/products/:id`       | Update product by ID |
| `DELETE` | `/products/:id`       | Delete product by ID |
| `GET`    | `/products?name=`     | Search by name       |
| `GET`    | `/products?location=` | Search by location   |

## Request Body

```json
{
  "name": "string",
  "sku": "string",
  "description": "string",
  "shop": "string",
  "location": "string",
  "price": "integer",
  "discount": "integer",
  "category": "string",
  "stock": "integer",
  "is_available": "boolean",
  "picture": "string"
}
```

## Response Example

```json
{
  "id": "590f5c38-e7cf-45c9-8b0a-0937f7de6fa4",
  "name": "Kelas Belajar Python",
  "shop": "Dicoding",
  "price": 1500000,
  "sku": "DCD01",
  "description": "This is a sample description of the product.",
  "location": "Bandung",
  "discount": 0,
  "category": "Course",
  "stock": 1000,
  "is_available": true,
  "picture": "https://www.shutterstock.com/image-vector/sample-red-square-grunge-stamp-260nw-338250266.jpg",
  "_links": [
    {
      "rel": "self",
      "href": "/products",
      "action": "POST",
      "types": ["application/json"]
    },
    {
      "rel": "self",
      "href": "/products/590f5c38-e7cf-45c9-8b0a-0937f7de6fa4/",
      "action": "GET",
      "types": ["application/json"]
    },
    {
      "rel": "self",
      "href": "/products/590f5c38-e7cf-45c9-8b0a-0937f7de6fa4/",
      "action": "PUT",
      "types": ["application/json"]
    },
    {
      "rel": "self",
      "href": "/products/590f5c38-e7cf-45c9-8b0a-0937f7de6fa4/",
      "action": "DELETE",
      "types": ["application/json"]
    }
  ]
}
```
