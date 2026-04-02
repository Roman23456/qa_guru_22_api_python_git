success_auth = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "Generated schema for Root",
    "type": "object",
    "properties": {
        "refresh": {
            "type": "string"
        },
        "access": {
            "type": "string"
        }
    },
    "required": [
        "refresh",
        "access"
    ]
}

base_error_schema = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "Generated schema for Root",
    "type": "object",
    "properties": {
        "detail": {
            "type": "string"
        }
    },
    "required": [
        "detail"
    ]
}

missing_field_error_schema_password = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "Missing Field Error Schema",
    "type": "object",
    "properties": {
        "password": {
            "type": "array",
            "items": {
                "type": "string"
            }
        }
    },
    "required": ["password"]
}

missing_field_error_schema_user = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "Missing Field Error Schema",
    "type": "object",
    "properties": {
        "password": {
            "type": "array",
            "items": {
                "type": "string"
            }
        }
    },
    "required": ["username"]
}

null_user_error_schema = {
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
null_password_error_schema = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "Null Password Error Schema",
    "type": "object",
    "properties": {
        "password": {
            "type": "array",
            "items": {
                "type": "string"
            }
        }
    },
    "required": ["password"]
}

true_password_error_schema = {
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
    "password"
  ],
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}

true_username_error_schema = {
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


wrong_credentials_auth = base_error_schema
unsupported_media_type = base_error_schema
