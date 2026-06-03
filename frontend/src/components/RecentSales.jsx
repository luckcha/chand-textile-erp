import { useEffect, useState } from "react";
import api from "../services/api";

export default function RecentSales() {

  const [sales, setSales] = useState([]);

  useEffect(() => {

    api.get("/reports/recent-sales/")
      .then((res) => {
        setSales(res.data);
      })
      .catch((err) => {
        console.log(err);
      });

  }, []);

  return (
    <div className="bg-white rounded-2xl shadow-sm p-6 border">

      <h2 className="text-xl font-bold mb-4">
        Recent Sales
      </h2>

      <div className="overflow-x-auto">

        <table className="w-full">

          <thead>

            <tr className="border-b">

              <th className="text-left py-3">
                Invoice
              </th>

              <th className="text-left py-3">
                Customer
              </th>

              <th className="text-left py-3">
                Amount
              </th>

            </tr>

          </thead>

          <tbody>

            {sales.map((sale) => (

              <tr
                key={sale.invoice_number}
                className="border-b hover:bg-gray-50"
              >

                <td className="py-3">
                  {sale.invoice_number}
                </td>

                <td>
                  {sale.customer}
                </td>

                <td>
                  ₹ {sale.amount}
                </td>

              </tr>

            ))}

          </tbody>

        </table>

      </div>

    </div>
  );
}