# API Reference

## Register

**Endpoint:** `/auth/register`
**Method:** `POST`

```json
{
  "email": "jon.snow@restart.com",
  "password": "StrongPassword123!",
  "first_name": "Jon",
  "last_name": "Snow"
}
```

## Login

**Endpoint:** `/auth/login`
**Method:** `POST`

```json
{
  "email": "jon.snow@restart.com",
  "password": "StrongPassword123!"
}
```

## Get Profile

**Endpoint:** `/profile`
**Method:** `GET`

```
Authorization: Bearer <access_token>
```

## Update Profile

**Endpoint:** `/profile`
**Method:** `PATCH`

```json
{
  "first_name": "Jon",
  "last_name": "Targaryen"
}
```

## Change Password

**Endpoint:** `/auth/change-password`
**Method:** `POST`

```json
{
  "current_password": "StrongPassword123!",
  "new_password": "EvenStronger456!"
}
```
