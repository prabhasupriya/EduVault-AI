# EduVault AI - API Guide

## Endpoints
1. **GET /**: Health check.
2. **GET /check-eligibility**: Pass `name`, `gpa`, and `dream_country` as parameters.
3. **GET /roi-estimate**: Pass `university` name to get salary vs. fee data.

## Running with Docker
Run `docker-compose up --build` to start the service.