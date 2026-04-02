change_club = {
  "type": "object",
  "properties": {
    "id": {
      "type": "integer"
    },
    "bookTitle": {
      "type": "string"
    },
    "bookAuthors": {
      "type": "string"
    },
    "publicationYear": {
      "type": "integer"
    },
    "description": {
      "type": "string"
    },
    "telegramChatLink": {
      "type": "string",
      "format": "uri"
    },
    "owner": {
      "type": "integer"
    },
    "members": {
      "type": "array",
      "items": {
        "type": "integer"
      }
    },
    "reviews": {
      "type": "array",
      "items": {}
    },
    "created": {
      "type": "string",
      "format": "date-time"
    },
    "modified": {
      "type": "string",
      "format": "date-time"
    }
  },
  "required": [
    "id",
    "bookTitle",
    "bookAuthors",
    "publicationYear",
    "description",
    "telegramChatLink",
    "owner",
    "members",
    "reviews",
    "created",
    "modified"
  ],
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}