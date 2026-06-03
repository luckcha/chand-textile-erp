import { useEffect, useState } from "react";

import api from "../services/api";
import MainLayout from "../layouts/MainLayout";
import StatCard from "../components/StatCard";

import SalesChart from "../components/SalesChart";
import RecentSales from "../components/RecentSales";
import LowStockWidget from "../components/LowStockWidget";

import {
  FaBox,
  FaUsers,
  FaTruck,
  FaShoppingCart,
  FaWarehouse,
  FaRupeeSign,
} from "react-icons/fa";

export default function Dashboard() {

  const [data, setData] = useState(null);

  useEffect(() => {

    api.get("/dashboard/")
      .then((response) => {
        setData(response.data);
      })
      .catch((error) => {
        console.log(error);
      });

  }, []);

  if (!data) {
    return (
      <MainLayout>
        <div className="flex justify-center items-center h-[70vh]">
          <h1 className="text-2xl font-semibold">
            Loading Dashboard...
          </h1>
        </div>
      </MainLayout>
    );
  }

  return (
    <MainLayout>

      {/* Header */}

      <div className="mb-8">

        <h1 className="text-3xl md:text-4xl font-bold text-slate-800">
          Dashboard Overview
        </h1>

        <p className="text-gray-500 mt-2">
          Welcome to Chand Textile ERP
        </p>

      </div>

      {/* Top Stats */}

      <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-6">

        <StatCard
          title="Products"
          value={data.total_products}
          icon={<FaBox />}
          color="bg-blue-600"
        />

        <StatCard
          title="Customers"
          value={data.total_customers}
          icon={<FaUsers />}
          color="bg-green-600"
        />

        <StatCard
          title="Suppliers"
          value={data.total_suppliers}
          icon={<FaTruck />}
          color="bg-purple-600"
        />

        <StatCard
          title="Sales"
          value={data.total_sales}
          icon={<FaShoppingCart />}
          color="bg-orange-500"
        />

      </div>

      {/* Second Row */}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mt-6">

        <StatCard
          title="Purchases"
          value={data.total_purchases}
          icon={<FaRupeeSign />}
          color="bg-red-500"
        />

        <StatCard
          title="Inventory Value"
          value={`₹ ${Number(
            data.inventory_value
          ).toLocaleString()}`}
          icon={<FaWarehouse />}
          color="bg-indigo-600"
        />

      </div>

      {/* Chart + Low Stock */}

      <div className="grid grid-cols-1 xl:grid-cols-3 gap-6 mt-8">

        <div className="xl:col-span-2">
          <SalesChart />
        </div>

        <LowStockWidget />

      </div>

      {/* Recent Sales */}

      <div className="mt-8">
        <RecentSales />
      </div>

    </MainLayout>
  );
}