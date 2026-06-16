# Quick Reference: Sacrament CRUD Operations

## Access Points

### Admin Panel Navigation
1. **Sidebar**: Click "Sacraments" (new menu item)
2. **Direct URL**: `/accounts/admin/sacraments/`

### From Member Profile
- Click "Add Sacrament" button in the Sacraments section
- Or navigate to the Sacraments page and filter by member

## Operations

### CREATE - Add New Sacrament Record
```
Button: "New Sacrament Record" (blue button)
Fields:
  - Member (required) - Dropdown select
  - Sacrament Type (required) - Baptism, First Communion, Confirmation, Marriage
  - Date Received (required) - Date picker
  - Minister (required) - Text input
  - Certificate Number (optional) - Text input
  - Remarks (optional) - Textarea
Response: Success notification + page refresh
```

### READ - View All Sacraments
```
Features:
  - Full table view with all sacraments
  - Color-coded sacrament type badges
  - Member name and community info
  - Search functionality
  - Filter by sacrament type
  - Sorting by any column
  - Pagination (25 per page)
  - Statistics cards (totals by type)
```

### UPDATE - Edit Existing Record
```
Button: Edit icon (pencil) on table row
Modal: Opens with pre-filled data
Changes: Modify any field
Response: Success notification + page refresh
```

### DELETE - Remove Record
```
Button: Delete icon (trash) on table row
Confirmation: Modal with member name and sacrament type
Permanent: Cannot be undone
Response: Success notification + page refresh
```

## Search & Filter

### By Member Name
- Type in search box
- Searches: christian_name, family_name

### By Minister Name
- Type in search box
- Matches minister field

### By Sacrament Type
- Select from dropdown:
  - All Sacrament Types (default)
  - Baptism
  - First Communion
  - Confirmation
  - Marriage

### Reset Filters
- Click "Reset" button to clear all filters

## Statistics Dashboard

Shows total count for each sacrament type:
- Baptisms: All records with sacrament_type='BAPTISM'
- First Communions: sacrament_type='FIRST_COMMUNION'
- Confirmations: sacrament_type='CONFIRMATION'
- Marriages: sacrament_type='MARRIAGE'

## Data Validation

All forms validate:
✓ Member selection is required
✓ Sacrament type is required
✓ Date is required and must be valid
✓ Minister name is required
✓ Certificate number is optional
✓ Remarks is optional (text only)

Invalid data shows inline error messages with field highlighting.

## Keyboard Shortcuts

- TAB: Navigate between fields
- ENTER: Submit form
- ESC: Close modal (cancel)

## Tips & Tricks

1. **Bulk Operations**: Use filters to narrow down, then edit one by one
2. **Member Filter**: From member detail page, "Add Sacrament" pre-selects that member
3. **Sorting**: Click column headers to sort (click again to reverse)
4. **Search**: Search works across member names and minister names simultaneously
5. **Date Format**: Use the calendar picker to avoid format errors

## Error Handling

If an error occurs:
- **Field errors**: Red border + error message below field
- **Server errors**: Toast notification with error message
- **Validation**: Form won't submit if required fields are empty

All errors are dismissible and the form can be corrected and resubmitted.

## Permissions

- Requires admin role to access
- Non-admin users see "Access Denied" error
- Each action (create/update/delete) is permission-checked server-side

## Performance

- DataTable pagination: 25 records per page (configurable)
- AJAX operations: No full page reload
- Loading states: Button shows spinner during save/delete
- Search: Real-time filtering with instant results

## Browser Compatibility

✓ Chrome/Chromium (latest)
✓ Firefox (latest)
✓ Safari (latest)
✓ Edge (latest)
✓ Mobile browsers (responsive design)

## Support Resources

- See `SACRAMENT_CRUD_DOCUMENTATION.md` for full technical details
- Check existing Member/Zone CRUD for similar patterns
- All code follows Django best practices and project conventions
