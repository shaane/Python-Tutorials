import Link from 'next/link';

const Sidebar = () => {
  return (
    <aside className="w-64 bg-white shadow-md">
      <div className="p-4">
        <h1 className="text-2xl font-bold">
          <Link href="/">8D System</Link>
        </h1>
      </div>
      <nav>
        <ul>
          <li>
            <Link href="/" className="block p-4 hover:bg-gray-200">
              Dashboard
            </Link>
          </li>
          <li>
            <Link href="/incidents" className="block p-4 hover:bg-gray-200">
              Incidents
            </Link>
          </li>
          <li>
            <Link href="/settings" className="block p-4 hover:bg-gray-200">
              Settings
            </Link>
          </li>
        </ul>
      </nav>
    </aside>
  );
};

export default Sidebar;