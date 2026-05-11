CREATE TABLE dim_product (
    product_id SERIAL PRIMARY KEY,
    pcode VARCHAR(20) UNIQUE,
    description VARCHAR(255),
    type VARCHAR(100),
    supplier VARCHAR(255),
    price NUMERIC(10,2),
    cost NUMERIC(10,2)
);

CREATE TABLE dim_customer (
    customer_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(255)
);

CREATE TABLE dim_time (
    time_id SERIAL PRIMARY KEY,
    full_date DATE,
    day INT,
    month INT,
    year INT
);

CREATE TABLE dim_category (
    category_id SERIAL PRIMARY KEY,
    category_name VARCHAR(100)
);

CREATE TABLE fact_sales (
    sale_id SERIAL PRIMARY KEY,
    product_id INT,
    customer_id INT,
    time_id INT,
    category_id INT,
    qty INT,
    price NUMERIC(10,2),
    cost NUMERIC(10,2),
    total_sales NUMERIC(10,2),

    CONSTRAINT fk_product
        FOREIGN KEY(product_id)
        REFERENCES dim_product(product_id),

    CONSTRAINT fk_customer
        FOREIGN KEY(customer_id)
        REFERENCES dim_customer(customer_id),

    CONSTRAINT fk_time
        FOREIGN KEY(time_id)
        REFERENCES dim_time(time_id),

    CONSTRAINT fk_category
        FOREIGN KEY(category_id)
        REFERENCES dim_category(category_id)
);