import { FaBars } from "react-icons/fa";

export default function Navbar({ toggleSidebar }) {
  return (
    <div
      className="
        bg-white
        shadow-sm
        h-16
        flex
        items-center
        justify-between
        px-4
        md:px-8
      "
    >
      <div className="flex items-center gap-4">

        <button
          onClick={toggleSidebar}
          className="md:hidden text-xl"
        >
          <FaBars />
        </button>

        <h2 className="text-xl font-semibold">
          Dashboard
        </h2>

      </div>

      <div className="flex items-center gap-4">

        <div className="hidden sm:block text-right">

          <p className="font-semibold">
            Admin
          </p>

          <p className="text-xs text-gray-500">
            Chand Textiles
          </p>

        </div>

        <div
          className="
            w-10
            h-10
            rounded-full
            bg-blue-600
            text-white
            flex
            items-center
            justify-center
          "
        >
          A
        </div>

      </div>
    </div>
  );
}