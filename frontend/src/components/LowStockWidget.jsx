import { useEffect, useState } from "react";
import api from "../services/api";

export default function LowStockWidget() {

  const [products, setProducts] = useState([]);

  useEffect(() => {

    api.get("/reports/low-stock/")
      .then((res) => {
        setProducts(res.data);
      })
      .catch((err) => {
        console.log(err);
      });

  }, []);

  return (
    <div className="bg-white rounded-2xl shadow-sm p-6 border">

      <h2 className="text-xl font-bold mb-4">
        Low Stock Alert
      </h2>

      {products.length === 0 && (
        <p className="text-green-600">
          No Low Stock Products
        </p>
      )}

      {products.map((product) => (

        <div
          key={product.name}
          className="
            flex
            justify-between
            py-3
            border-b
          "
        >

          <span>
            {product.name}
          </span>

          <span className="font-bold text-red-600">
            {product.stock}
          </span>

        </div>

      ))}

    </div>
  );
}