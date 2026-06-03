import {
  FaTachometerAlt,
  FaBox,
  FaUsers,
  FaTruck,
  FaShoppingCart,
  FaFileInvoiceDollar,
  FaTimes,
} from "react-icons/fa";

import { Link, useLocation } from "react-router-dom";

export default function Sidebar({
  isOpen,
  closeSidebar,
}) {

  const location = useLocation();

  const menus = [
    {
      name: "Dashboard",
      path: "/",
      icon: <FaTachometerAlt />,
    },
    {
      name: "Products",
      path: "/products",
      icon: <FaBox />,
    },
    {
      name: "Customers",
      path: "/customers",
      icon: <FaUsers />,
    },
    {
      name: "Suppliers",
      path: "/suppliers",
      icon: <FaTruck />,
    },
    {
      name: "Sales",
      path: "/sales",
      icon: <FaShoppingCart />,
    },
    {
      name: "Reports",
      path: "/reports",
      icon: <FaFileInvoiceDollar />,
    },
  ];

  return (
    <>
      <div
        className={`
          fixed md:static
          top-0
          left-0
          z-50
          w-64
          h-screen
          bg-slate-900
          text-white
          transition-transform
          duration-300
          ${
            isOpen
              ? "translate-x-0"
              : "-translate-x-full md:translate-x-0"
          }
        `}
      >

        {/* Header */}

        <div
          className="
            flex
            justify-between
            items-center
            p-6
            border-b
            border-slate-700
          "
        >

          <div>

            <h1 className="text-2xl font-bold">
              Chand ERP
            </h1>

            <p className="text-xs text-slate-400 mt-1">
              Textile Management
            </p>

          </div>

          <button
            onClick={closeSidebar}
            className="md:hidden"
          >
            <FaTimes />
          </button>

        </div>

        {/* Menu */}

        <div className="p-4">

          {menus.map((item) => {

            const active =
              location.pathname === item.path;

            return (
              <Link
                key={item.name}
                to={item.path}
                onClick={closeSidebar}
                className={`
                  flex
                  items-center
                  gap-3
                  p-3
                  mb-2
                  rounded-xl
                  transition
                  ${
                    active
                      ? "bg-blue-600 text-white"
                      : "hover:bg-slate-800"
                  }
                `}
              >

                {item.icon}

                <span>
                  {item.name}
                </span>

              </Link>
            );

          })}

        </div>

        {/* Footer */}

        <div
          className="
            absolute
            bottom-0
            w-full
            p-4
            border-t
            border-slate-700
          "
        >

          <p className="text-xs text-slate-400">
            Chand Textile ERP
          </p>

          <p className="text-xs text-slate-500">
            Version 1.0
          </p>

        </div>

      </div>

      {/* Mobile Overlay */}

      {isOpen && (
        <div
          onClick={closeSidebar}
          className="
            fixed
            inset-0
            bg-black/40
            z-40
            md:hidden
          "
        />
      )}
    </>
  );
}