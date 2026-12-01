# E-Commerce Business Intelligence & Customer Analytics

## Data Dictionary

### 1. Customers

| Column | Data Type | Description | Key |
|---|---|---|---|
| customer_id | String | Unique identifier for the customer record associated with an order | PK / FK |
| customer_unique_id | String | Unique identifier representing the actual customer across orders | Business Key |
| customer_zip_code_prefix | Integer | Customer ZIP code prefix | Attribute |
| customer_city | String | Customer city | Attribute |
| customer_state | String | Customer state | Attribute |

**Business role:** Customer information used for customer segmentation, retention, RFM analysis and geographic analysis.

---

### 2. Orders

| Column | Data Type | Description | Key |
|---|---|---|---|
| order_id | String | Unique identifier for an order | PK |
| customer_id | String | Customer record associated with the order | FK |
| order_status | String | Current status of the order | Attribute |
| order_purchase_timestamp | DateTime | Date and time when the order was placed | Date |
| order_approved_at | DateTime | Date and time when payment was approved | DateTime |
| order_delivered_carrier_date | DateTime | Date when the order was handed to the carrier | DateTime |
| order_delivered_customer_date | DateTime | Date when the order was delivered to the customer | DateTime |
| order_estimated_delivery_date | DateTime | Estimated delivery date | Date |

**Business role:** Central order-level transaction entity.

---

### 3. Order Items

| Column | Data Type | Description | Key |
|---|---|---|---|
| order_id | String | Order associated with the item | FK |
| order_item_id | Integer | Sequential item number within an order | Composite Key Component |
| product_id | String | Product purchased | FK |
| seller_id | String | Seller responsible for the item | FK |
| shipping_limit_date | DateTime | Seller shipping deadline | DateTime |
| price | Decimal | Selling price of the product item | Measure |
| freight_value | Decimal | Freight value associated with the item | Measure |

**Business role:** Main item-level sales transaction table.

**Important:** An order can contain multiple order items.

---

### 4. Payments

| Column | Data Type | Description | Key |
|---|---|---|---|
| order_id | String | Order associated with the payment | FK |
| payment_sequential | Integer | Sequence number of payment for an order | Composite Key Component |
| payment_type | String | Payment method | Attribute |
| payment_installments | Integer | Number of installments | Attribute |
| payment_value | Decimal | Value of the payment | Measure |

**Business role:** Payment transaction information.

**Important:** One order can have multiple payment records.

---

### 5. Products

| Column | Data Type | Description | Key |
|---|---|---|---|
| product_id | String | Unique product identifier | PK |
| product_category_name | String | Product category in Portuguese | Attribute |
| product_name_lenght | Decimal | Product name character count | Attribute |
| product_description_lenght | Decimal | Product description character count | Attribute |
| product_photos_qty | Decimal | Number of product photographs | Attribute |
| product_weight_g | Decimal | Product weight in grams | Attribute |
| product_length_cm | Decimal | Product length in centimeters | Attribute |
| product_height_cm | Decimal | Product height in centimeters | Attribute |
| product_width_cm | Decimal | Product width in centimeters | Attribute |

**Business role:** Product dimension used for product and category analysis.

---

### 6. Sellers

| Column | Data Type | Description | Key |
|---|---|---|---|
| seller_id | String | Unique seller identifier | PK |
| seller_zip_code_prefix | Integer | Seller ZIP code prefix | Attribute |
| seller_city | String | Seller city | Attribute |
| seller_state | String | Seller state | Attribute |

**Business role:** Seller dimension used for seller performance and geographic analysis.

---

### 7. Reviews

| Column | Data Type | Description | Key |
|---|---|---|---|
| review_id | String | Review identifier | PK |
| order_id | String | Order associated with the review | FK |
| review_score | Integer | Customer rating from 1 to 5 | Measure |
| review_comment_title | String | Review title | Text |
| review_comment_message | String | Review message | Text |
| review_creation_date | DateTime | Review creation date | Date |
| review_answer_timestamp | DateTime | Seller/platform response timestamp | DateTime |

**Business role:** Customer satisfaction and review analysis.

---

### 8. Geolocation

| Column | Data Type | Description | Key |
|---|---|---|---|
| geolocation_zip_code_prefix | Integer | ZIP code prefix | Business Key |
| geolocation_lat | Decimal | Latitude | Attribute |
| geolocation_lng | Decimal | Longitude | Attribute |
| geolocation_city | String | City | Attribute |
| geolocation_state | String | State | Attribute |

**Business role:** Geographic lookup information.

**Important:** The source contains more than 1 million rows and substantial duplicate records. It should be cleaned and aggregated before being used in the analytical model.

---

### 9. Product Category Translation

| Column | Data Type | Description | Key |
|---|---|---|---|
| product_category_name | String | Original Portuguese category name | PK / FK |
| product_category_name_english | String | English translation of category name | Attribute |

**Business role:** Lookup table used to translate product categories into English for reporting.

---

# Data Relationships

```text
DimCustomer
     │
     │ 1 : Many
     ▼
   Orders
     │
     ├──────────────► Payments
     │
     ├──────────────► Reviews
     │
     │ 1 : Many
     ▼
 Order Items
     │
     ├──────────────► DimProduct
     │
     └──────────────► DimSeller
## Analytical modeling notes

- `orders` is at one row per order. `order_items`, `payments`, and `reviews` can each have multiple rows per order.
- Aggregate item sales to the order or reporting grain before joining to payments or reviews. Joining all detail tables directly can multiply rows and overstate sums.
- `customer_id` identifies an order-specific customer record. Use `customer_unique_id` when analyzing people across multiple orders.
- The project keeps product price and freight as separate measures. The dashboard's product sales metric excludes freight.
- Geolocation contains many records per ZIP prefix. Deduplicate or aggregate it before joining to customer or seller records.
- Delivery performance should be calculated only for delivered orders with the required actual and estimated timestamps.

