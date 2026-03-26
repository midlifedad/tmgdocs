"use client";

import { useSession, signOut } from "next-auth/react";
import { Button } from "@/components/ui/button";

export default function HomePage() {
  const { data: session } = useSession();

  return (
    <div className="min-h-screen flex items-center justify-center bg-background">
      <div className="text-center space-y-4">
        <h1 className="text-3xl font-bold text-foreground">TMG Docs</h1>
        <p className="text-muted-foreground">
          Welcome, {session?.user?.name || session?.user?.email || "User"}
        </p>
        <Button
          variant="outline"
          onClick={() => signOut({ callbackUrl: "/login" })}
        >
          Sign Out
        </Button>
      </div>
    </div>
  );
}
