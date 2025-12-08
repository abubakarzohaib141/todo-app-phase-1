# Testing New Features - Phase II Enhanced

## Quick Test Checklist

### 1. **Test Priority Feature**

In Swagger UI (`http://localhost:8000/docs`):

1. Create a todo with high priority:
```json
{
  "title": "Urgent meeting",
  "description": "Board meeting at 3pm",
  "priority": "high",
  "tags": ["work", "urgent"],
  "completed": false
}
```

2. Create another with low priority:
```json
{
  "title": "Buy coffee",
  "description": "Get some beans",
  "priority": "low",
  "tags": ["shopping"],
  "completed": false
}
```

3. Test filter by priority:
- In GET `/api/todos`, add query param: `priority=high`
- Should only return high priority todos

---

### 2. **Test Tags Feature**

1. Create todo with multiple tags:
```json
{
  "title": "Project work",
  "description": "Complete project deliverables",
  "priority": "high",
  "tags": ["work", "project", "deadline"],
  "completed": false
}
```

2. Tags will show as purple badges in frontend

3. Test tag filter: `tag=work` query param
- Returns all todos with "work" tag

---

### 3. **Test Search Feature**

Test cases:
- Search by title: `/api/todos?search=meeting`
- Search by description: `/api/todos?search=coffee`
- Case insensitive search

In Frontend:
- Type in search box
- Should filter todos in real-time

---

### 4. **Test Sorting**

Different sort options:

```bash
# Sort by priority (high first)
http://localhost:8000/api/todos?sort_by=priority&sort_order=desc

# Sort by title alphabetically
http://localhost:8000/api/todos?sort_by=title&sort_order=asc

# Sort by date created (newest first)
http://localhost:8000/api/todos?sort_by=created_at&sort_order=desc
```

In Frontend:
- Use "Sort By" dropdown to select different options
- Use "Ascending/Descending" to reverse order

---

### 5. **Test Status Filter**

Filter by completion:
```bash
# Only pending todos
http://localhost:8000/api/todos?completed=false

# Only completed todos
http://localhost:8000/api/todos?completed=true
```

In Frontend:
- Use "All Status" dropdown
- Select "Pending" or "Done"

---

### 6. **Test Combined Filters**

All filters work together:

```bash
http://localhost:8000/api/todos?search=meeting&priority=high&completed=false&sort_by=priority&sort_order=desc
```

This returns:
- Todos matching "meeting" in title/description
- With HIGH priority
- That are NOT completed
- Sorted by priority (descending)

---

## Frontend Visual Testing

### Add Todo with All Features:
1. Go to `http://localhost:3000/todos`
2. Fill in:
   - Title: "Complete Q4 report"
   - Description: "Quarterly business report"
   - Priority: "High"
   - Tags: "work, urgent, reporting"
3. Click "Add"
4. Should see:
   - ✅ Todo added to list
   - 🔴 Red priority badge (high)
   - 🟣 Purple tags (work, urgent, reporting)

### Test Search:
1. Create 3-4 todos with different names
2. Type in "Search todos..." box
3. Should filter results in real-time
4. Clear search to see all again

### Test Filters:
1. Create todos with:
   - High & Low priority
   - Some marked as done
2. Try filtering:
   - By High priority only
   - By "Done" status only
   - Combination: High + Pending

### Test Sorting:
1. Create 3 todos with:
   - Different priorities: High, Low, Medium
   - Different titles: "Zebra", "Apple", "Banana"
2. Sort by:
   - Priority (should show High first)
   - Title A-Z (should show Apple first)
   - Date Created (should show newest first)

---

## Database Schema Changes

The todos table now includes:

```python
- priority: Enum (low, medium, high) - default: medium
- tags: List[str] - default: []
- due_date: Optional[datetime] - default: None
```

Existing todos will have:
- priority = "medium" (default)
- tags = [] (empty list)
- due_date = None

---

## API Endpoints Reference

### Get todos with filters:
```
GET /api/todos?search=&priority=&completed=&sort_by=&sort_order=
```

**Query Parameters:**
- `search` (string) - Search title or description
- `priority` (string) - Filter by priority: "high", "medium", "low"
- `completed` (boolean) - Filter by status: true/false
- `tag` (string) - Filter by tag
- `sort_by` (string) - Sort field: "created_at", "priority", "title"
- `sort_order` (string) - Sort direction: "asc", "desc"
- `skip` (int) - Pagination offset
- `limit` (int) - Pagination limit

**Example requests:**
```bash
# Get all high priority pending todos
GET /api/todos?priority=high&completed=false

# Search for "project" and sort by priority
GET /api/todos?search=project&sort_by=priority

# Get todos with "work" tag, completed ones, newest first
GET /api/todos?tag=work&completed=true&sort_by=created_at
```

---

## Common Test Scenarios

### Scenario 1: Task Management
1. Create "Buy groceries" (Low priority, tag: shopping)
2. Create "Finish report" (High priority, tag: work)
3. Create "Call client" (Medium priority, tag: work, sales)
4. Filter by "work" tag - should see 2 todos
5. Sort by priority - "Finish report" should be first

### Scenario 2: Daily Workflow
1. Create 5 random todos
2. Search for "Call" - finds "Call client"
3. Mark "Finish report" as done
4. Filter status to "Done" - only shows completed
5. Sort by date - newest first

### Scenario 3: Priority Management
1. Create todos: High=2, Medium=2, Low=2
2. Filter by "High" - should see 2
3. Sort by Priority (desc) - High items first
4. Change one High to Medium, refresh
5. Filter still shows only High items (1 now)

---

## Expected Behavior

✅ **Search** - Instant, as you type, searches title + description
✅ **Priority** - Color badges (🔴 High, 🟡 Medium, 🟢 Low)
✅ **Tags** - Purple badges, searchable individually
✅ **Status** - Filter shows completed or pending
✅ **Sorting** - Reorders list instantly
✅ **Combined** - All filters work together seamlessly

---

## Troubleshooting

If priority badge doesn't show:
- Make sure priority field is in response from API
- Check browser console for errors

If search doesn't work:
- Ensure backend is restarted
- Check API logs for query params

If tags aren't appearing:
- Make sure tags array is sent in POST request
- Check that tags are comma-separated in form

If sorting fails:
- Try sorting by "Date Created" first
- Check sort_by and sort_order params in URL

---

## Next Steps

After testing:
1. Deploy to production (Render + Vercel)
2. Record demo video showing all features
3. Submit to hackathon
4. Move to Phase III (AI Chatbot)
