# StockMaster Application Flow Documentation

## Complete Application Flow

### 1. User Authentication Flow
```
┌─────────────┐
│ Landing Page│
└──────┬──────┘
       │
       ├───→ Register → Email Verification → Profile Setup → Dashboard
       │
       └───→ Login → Role Check → Dashboard
```

### 2. Receipt Flow (Incoming Stock)
```
┌──────────────┐
│ Create Receipt│ (Status: Draft)
└──────┬───────┘
       │
       ├───→ Add Items (Products, Quantities, Prices)
       │
       ├───→ Save as Draft (Can Edit)
       │
       ├───→ Mark as Ready (Status: Ready)
       │
       ├───→ Validate Receipt
       │       ├───→ Check Items Exist
       │       ├───→ Update Stock (Atomic Transaction)
       │       ├───→ Create Ledger Entries
       │       └───→ Mark as Done (Status: Done)
       │
       └───→ View Receipt Details
```

### 3. Delivery Flow (Outgoing Stock)
```
┌──────────────┐
│Create Delivery│ (Status: Draft)
└──────┬───────┘
       │
       ├───→ Add Items (Products, Quantities)
       │
       ├───→ Save as Draft (Can Edit)
       │
       ├───→ Mark as Picking (Status: Picking)
       │
       ├───→ Mark as Ready (Status: Ready)
       │
       ├───→ Validate Delivery
       │       ├───→ Check Stock Availability
       │       ├───→ Verify Quantities Available
       │       ├───→ Update Stock (Atomic Transaction)
       │       ├───→ Create Ledger Entries
       │       └───→ Mark as Done (Status: Done)
       │
       └───→ View Delivery Details
```

### 4. Transfer Flow (Internal Movement)
```
┌──────────────┐
│Create Transfer│ (Status: Draft)
└──────┬───────┘
       │
       ├───→ Select Source Warehouse/Location
       ├───→ Select Destination Warehouse/Location
       │
       ├───→ Add Items (Products, Quantities)
       │
       ├───→ Save as Draft (Can Edit)
       │
       ├───→ Mark as Waiting (Status: Waiting)
       │
       ├───→ Validate Transfer
       │       ├───→ Check Stock at Source
       │       ├───→ Verify Quantities Available
       │       ├───→ Decrease Source Stock (Atomic)
       │       ├───→ Increase Destination Stock (Atomic)
       │       ├───→ Create Ledger Entries
       │       └───→ Mark as Done (Status: Done)
       │
       └───→ View Transfer Details
```

### 5. Adjustment Flow (Stock Correction)
```
┌──────────────┐
│Create Adjustment│
└──────┬───────┘
       │
       ├───→ Select Product, Warehouse, Location
       │
       ├───→ System Shows Recorded Quantity
       │
       ├───→ Enter Counted Quantity
       │
       ├───→ System Calculates Difference
       │
       ├───→ Enter Reason & Notes
       │
       ├───→ Save Adjustment
       │       ├───→ Update Stock (Atomic Transaction)
       │       ├───→ Create Ledger Entry
       │       └───→ Saved Immediately
       │
       └───→ View Adjustment Details
```

### 6. Product Management Flow
```
┌──────────────┐
│Product List   │
└──────┬───────┘
       │
       ├───→ Add New Product
       │       ├───→ Enter Details (Name, SKU, Category)
       │       ├───→ Set Reorder Level
       │       ├───→ Upload Image
       │       └───→ Save
       │
       ├───→ Edit Product
       │
       ├───→ View Product Details
       │       ├───→ View Stock Levels
       │       ├───→ View Movement History
       │       └───→ View Related Documents
       │
       └───→ Delete/Deactivate Product
```

### 7. Dashboard Flow
```
┌──────────────┐
│   Dashboard   │
└──────┬───────┘
       │
       ├───→ View KPIs
       │       ├───→ Total Products
       │       ├───→ Total Stock Quantity
       │       ├───→ Low Stock Items
       │       └───→ Out of Stock Items
       │
       ├───→ Quick Actions
       │       ├───→ New Receipt
       │       ├───→ New Delivery
       │       ├───→ New Transfer
       │       └───→ New Adjustment
       │
       ├───→ Recent Activity
       │       ├───→ Recent Receipts
       │       ├───→ Recent Deliveries
       │       └───→ Recent Transfers
       │
       └───→ Low Stock Alerts
```

### 8. History/Ledger Flow
```
┌──────────────┐
│ Stock History │
└──────┬───────┘
       │
       ├───→ Filter by:
       │       ├───→ Product
       │       ├───→ Warehouse
       │       ├───→ Move Type
       │       ├───→ Date Range
       │       └───→ Search
       │
       └───→ View Movement Details
               ├───→ Date & Time
               ├───→ Product Info
               ├───→ From/To Locations
               ├───→ Quantity Change
               ├───→ Reference Document
               └───→ User Who Performed
```

## Status Transition Rules

### Receipt Status Flow
- **Draft** → Can Edit, Can Delete
- **Draft** → **Ready** → Can Validate
- **Ready** → **Done** → (After Validation, Stock Updated)
- **Done** → Cannot Edit, Read-Only

### Delivery Status Flow
- **Draft** → Can Edit, Can Delete
- **Draft** → **Picking** → (Items Being Picked)
- **Picking** → **Ready** → (Items Packed, Ready to Ship)
- **Ready** → **Done** → (After Validation, Stock Updated)
- **Done** → Cannot Edit, Read-Only

### Transfer Status Flow
- **Draft** → Can Edit, Can Delete
- **Draft** → **Waiting** → (Awaiting Validation)
- **Waiting** → **Done** → (After Validation, Stock Moved)
- **Done** → Cannot Edit, Read-Only

## Stock Update Rules

1. **Receipt Validation:**
   - Increases stock at warehouse/location
   - Creates positive ledger entry
   - Transaction is atomic (all or nothing)

2. **Delivery Validation:**
   - Checks stock availability first
   - Decreases stock at warehouse/location
   - Creates negative ledger entry
   - Prevents negative stock (except adjustments)

3. **Transfer Validation:**
   - Checks source stock availability
   - Decreases source stock
   - Increases destination stock
   - Creates two ledger entries (out + in)

4. **Adjustment:**
   - Calculates difference (counted - recorded)
   - Updates stock by difference amount
   - Can result in negative stock
   - Creates ledger entry with reason

## Navigation Flow
```
Dashboard
  ├───→ Products
  │       ├───→ List
  │       ├───→ Add/Edit
  │       └───→ Detail
  │
  ├───→ Operations
  │       ├───→ Receipts
  │       │       ├───→ List
  │       │       ├───→ Add/Edit
  │       │       ├───→ Detail
  │       │       └───→ Validate
  │       │
  │       ├───→ Deliveries
  │       │       ├───→ List
  │       │       ├───→ Add/Edit
  │       │       ├───→ Detail
  │       │       └───→ Validate
  │       │
  │       ├───→ Transfers
  │       │       ├───→ List
  │       │       ├───→ Add/Edit
  │       │       ├───→ Detail
  │       │       └───→ Validate
  │       │
  │       └───→ Adjustments
  │               ├───→ List
  │               ├───→ Add
  │               └───→ Detail
  │
  ├───→ History
  │       └───→ Stock Movements/Ledger
  │
  └───→ Profile
          └───→ User Settings
```

