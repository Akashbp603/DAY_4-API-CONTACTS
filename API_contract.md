mark down 
# student Api contract
# end point
POST /students

## request body
{
    "name": "akash"
    "department": "ECE"
    "age": 23
}

## sucess response
satus: 201 created

## request body

{
  "name": "",
  "department": "ECE",
  "age": -5
}

## validation error
status:422 unprocessable entity

## validation rules
- Name must not be empty 
- department must not be empty
- Age must be grater than 0

##  error response

{
  "detail": [
    {
      "type": "string_too_short",
      "loc": [
        "body",
        "name"
      ],
      "msg": "String should have at least 1 character",
      "input": "",
      "ctx": {
        "min_length": 1
      }
    },
    {
      "type": "greater_than",
      "loc": [
        "body",
        "age"
      ],
      "msg": "Input should be greater than 0",
      "input": -5,
      "ctx": {
        "gt": 0
      }
    }
  ]