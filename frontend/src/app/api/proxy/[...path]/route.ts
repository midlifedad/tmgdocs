/**
 * API Proxy Route
 *
 * Proxies requests to the backend to avoid CORS issues.
 * Injects X-User-Email header from NextAuth session for authentication.
 */

import { NextRequest, NextResponse } from "next/server";
import { auth } from "@/lib/auth";

const BACKEND_URL = process.env.BACKEND_URL || "http://localhost:3030";

async function proxyRequest(req: NextRequest, path: string[]) {
  // Build target path without trailing slash (backend has redirect_slashes=False)
  const targetPath = `/api/${path.join("/")}`;
  const url = new URL(targetPath, BACKEND_URL);

  // Copy query params
  req.nextUrl.searchParams.forEach((value, key) => {
    url.searchParams.set(key, value);
  });

  // Forward headers
  const headers: HeadersInit = {};
  req.headers.forEach((value, key) => {
    // Skip host header to avoid issues
    if (key.toLowerCase() !== "host") {
      headers[key] = value;
    }
  });

  // Inject authenticated user's email from NextAuth session
  const session = await auth();
  if (session?.user?.email) {
    headers["X-User-Email"] = session.user.email;
  }

  // Handle body - for multipart/form-data, pass as buffer; otherwise as text
  let body: BodyInit | undefined;
  if (req.body && req.method !== "GET" && req.method !== "HEAD") {
    const contentType = req.headers.get("content-type") || "";
    if (contentType.includes("multipart/form-data")) {
      // For file uploads, pass the body as ArrayBuffer
      body = await req.arrayBuffer();
    } else {
      body = await req.text();
    }
  }

  try {
    const response = await fetch(url.toString(), {
      method: req.method,
      headers,
      body,
    });

    // Create response with same status and headers
    const responseHeaders = new Headers();
    response.headers.forEach((value, key) => {
      responseHeaders.set(key, value);
    });

    const responseBody = await response.text();

    return new NextResponse(responseBody, {
      status: response.status,
      statusText: response.statusText,
      headers: responseHeaders,
    });
  } catch (error) {
    console.error("Proxy error:", error);
    return NextResponse.json(
      { error: "Failed to proxy request" },
      { status: 502 }
    );
  }
}

export async function GET(
  req: NextRequest,
  { params }: { params: Promise<{ path: string[] }> }
) {
  const { path } = await params;
  return proxyRequest(req, path);
}

export async function POST(
  req: NextRequest,
  { params }: { params: Promise<{ path: string[] }> }
) {
  const { path } = await params;
  return proxyRequest(req, path);
}

export async function PUT(
  req: NextRequest,
  { params }: { params: Promise<{ path: string[] }> }
) {
  const { path } = await params;
  return proxyRequest(req, path);
}

export async function DELETE(
  req: NextRequest,
  { params }: { params: Promise<{ path: string[] }> }
) {
  const { path } = await params;
  return proxyRequest(req, path);
}

export async function PATCH(
  req: NextRequest,
  { params }: { params: Promise<{ path: string[] }> }
) {
  const { path } = await params;
  return proxyRequest(req, path);
}
