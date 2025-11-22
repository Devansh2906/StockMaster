# StockMaster Application Flow

## Standard Inventory Management Flow

### 1. Authentication Flow
```
Landing Page → Register/Login → Dashboard
```

### 2. Receipt Flow (Incoming Stock)
```
Create Receipt (Draft) → Add Items → Mark as Ready → Validate → Stock Updated → Done
```

### 3. Delivery Flow (Outgoing Stock)
```
Create Delivery (Draft) → Add Items → Mark Picking → Mark Ready → Validate → Stock Updated → Done
```

### 4. Transfer Flow (Internal Movement)
```
Create Transfer (Draft) → Add Items → Mark Waiting → Validate → Stock Moved → Done
```

### 5. Adjustment Flow (Stock Correction)
```
Create Adjustment → Enter Counted Quantity → System Calculates Difference → Stock Updated → Saved
```

### 6. Product Management Flow
```
View Products → Add/Edit Product → Set Reorder Level → View Stock Levels
```

### 7. Dashboard Flow
```
Login → Dashboard → View KPIs → Quick Actions → Navigate to Operations
```

### 8. History/Ledger Flow
```
View History → Filter by Product/Warehouse/Type → View Stock Movements
```

## Status Workflows

### Receipt Status Flow
- **Draft** → **Waiting** → **Ready** → **Done**
- Only Ready receipts can be validated
- Validation updates stock and creates ledger entries

### Delivery Status Flow
- **Draft** → **Picking** → **Ready** → **Done**
- Only Ready deliveries can be validated
- Validation checks stock availability before updating

### Transfer Status Flow
- **Draft** → **Waiting** → **Done**
- Only Waiting transfers can be validated
- Validation moves stock from source to destination

## Stock Update Flow
```
Operation Created → Status Changed to Ready/Waiting → Validate → 
Check Stock Availability → Update Stock (Atomic) → Create Ledger Entry → 
Mark as Done
```

