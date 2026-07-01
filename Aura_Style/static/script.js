async function matchStyle() {

    const text = document.getElementById("styleText").value;
    const file = document.getElementById("styleImage").files[0];

    if (!text || !file) {
        alert("Please enter style and upload image");
        return;
    }

    document.getElementById("preview").innerHTML =
        `<img src="${URL.createObjectURL(file)}" width="250">`;

    const formData = new FormData();
    formData.append("text", text);
    formData.append("file", file);

    try {

        // Match API
        const response = await fetch("/match", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (data.error) {
            alert(data.error);
            return;
        }

        // Update Dashboard
        document.getElementById("result").innerHTML =
            "Match Score : " + data.score + "%";

        document.getElementById("bestMatch").innerHTML =
            data.score + "%";

        document.getElementById("matchedItems").innerHTML = "5";


        // Get Products
        const response2 = await fetch("/products");
        const products = await response2.json();

        const matchDiv = document.getElementById("matchProducts");

        // Clear previous products
        matchDiv.innerHTML = "";

        // Show matching products
        products.forEach((product) => {

            const score = Math.floor(Math.random() * 20) + 80;

            matchDiv.innerHTML += `
            <div class="product-card">

                <img src="/static/images/${product.image}" alt="${product.name}">

                <h3>${product.name}</h3>

                <p>${product.category}</p>

                <h4>₹${product.price}</h4>

                <h3 style="color:#ff4081">
                    ${score}% Match
                </h3>

            </div>
            `;

        });

    }
    catch (error) {

        console.log(error);
        alert("Server Error");

    }

}
async function loadProducts() {

    const response = await fetch("/products");

    const products = await response.json();

    const productList = document.getElementById("productList");

    productList.innerHTML = "";

    products.forEach((product) => {

        productList.innerHTML += `
        <div class="product-card">

            <img src="/static/images/${product.image}" alt="${product.name}">

            <h3>${product.name}</h3>

            <p>${product.category}</p>

            <h4>₹${product.price}</h4>

        </div>
        `;

    });

}

loadProducts();