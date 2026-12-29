# tokens.json - how to fill it

```json
{
  "handle": "@name",
  "colors": { "background": "#______", "text": "#______", "accent": "#______" },
  "fonts": {
    "heading": { "family": "Name", "files": [ { "file": "brand/assets/fonts/name-700.ttf", "weight": 700 } ] },
    "body": { "family": "Name", "files": [ { "file": "brand/assets/fonts/name-400.ttf", "weight": 400 } ] }
  }
}
```
`background` and `text` are needed. Add any other role by name. In a preset they become `--color-background` and `--font-heading`.
