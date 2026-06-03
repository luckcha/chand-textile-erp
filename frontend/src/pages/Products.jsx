import { useEffect, useState } from "react";
import MainLayout from "../layouts/MainLayout";
import api from "../services/api";

export default function Products() {

  const [products, setProducts] = useState([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    fetchProducts();
  }, []);

  const fetchProducts = async () => {
    try {
      const response = await api.get("/products/");
      setProducts(response.data);
    } catch (error) {
      console.log(error);
    }
  };

  const filteredProducts = products.filter((product) =>
    product.name
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  return (
    <MainLayout>

      <div className="mb-8">

        <h1 className="text-3xl font-bold">
          Products
        </h1>

        <p className="text-gray-500 mt-2">
          Manage inventory products
        </p>

      </div>

      <div className="bg-white rounded-2xl shadow-sm border p-6">

        <div className="mb-6">

          <input
            type="text"
            placeholder="Search Product..."
            value={search}
            onChange={(e) =>
              setSearch(e.target.value)
            }
            className="
              w-full
              md:w-80
              border
              rounded-xl
              px-4
              py-3
            "
          />

        </div>

        <div className="overflow-x-auto">

          <table className="w-full">

            <thead>

              <tr className="border-b">

                <th className="text-left py-3">
                  Name
                </th>

                <th className="text-left py-3">
                  SKU
                </th>

                <th className="text-left py-3">
                  Color
                </th>

                <th className="text-left py-3">
                  Stock
                </th>

                <th className="text-left py-3">
                  Buy Price
                </th>

                <th className="text-left py-3">
                  Sell Price
                </th>

              </tr>

            </thead>

            <tbody>

              {filteredProducts.map((product) => (

                <tr
                  key={product.id}
                  className="
                    border-b
                    hover:bg-gray-50
                  "
                >

                  <td className="py-3">
                    {product.name}
                  </td>

                  <td>
                    {product.sku}
                  </td>

                  <td>
                    {product.color}
                  </td>

                  <td>
                    {product.current_stock}
                  </td>

                  <td>
                    ₹ {product.buy_price}
                  </td>

                  <td>
                    ₹ {product.sell_price}
                  </td>

                </tr>

              ))}

            </tbody>

          </table>

        </div>

      </div>

    </MainLayout>
  );
}