from database import collection

products = [

    {
        "name":"Pink Party Dress",
        "category":"Party Wear",
        "price":1999,
        "image":"dress.png"
    },

    {
        "name":"Blue Jeans",
        "category":"Casual",
        "price":1499,
        "image":"jeans.png"
    },

    {
    "name":"White Formal Shirt",
    "category":"Formal",
    "price":999,
    "image":"shirt.png"
    },

    {
        "name":"Traditional Saree",
        "category":"Traditional",
        "price":2999,
        "image":"saree.png"
    },

    {
        "name":"Running Shoes",
        "category":"Sports",
        "price":2499,
        "image":"shoes.png"
    }

]

collection.delete_many({})

collection.insert_many(products)

print("Products Inserted Successfully")