registration_schema = {
  "type": "object",
  "properties": {
    "id": {
      "type": "integer"
    },
    "username": {
      "type": "string"
    },
    "firstName": {
      "type": "string"
    },
    "lastName": {
      "type": "string"
    },
    "email": {
      "type": "string"
    },
    "remoteAddr": {
      "type": "string"
    }
  },
  "required": [
    "id",
    "username",
    "firstName",
    "lastName",
    "email",
    "remoteAddr"
  ],
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}

registration_schema_error_name = {
  "type": "object",
  "properties": {
    "username": {
      "type": "array",
      "items": {
        "type": "string"
      }
    }
  },
  "required": [
    "username"
  ],
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}

registration_schema_error_content_type_text_html = {
    "type": "object",
    "properties": {
        "detail": {
            "type": "string"
        }
    },
    "required": [
        "detail"
    ],
    "$schema": "https://json-schema.org/draft/2020-12/schema"
}