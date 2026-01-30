import { useState } from "react";
import { Link } from "react-router-dom";
import { Navbar } from "@/components/layout/Navbar";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Badge } from "@/components/ui/badge";
import {
  LayoutDashboard, Package, Users, FileText, Settings, TrendingUp, Eye,
  Phone, Mail, MapPin, Calendar, Clock, ChevronRight, Plus, BarChart3,
  Sun, Zap, Battery, Wrench, Building2, Star, ArrowUpRight
} from "lucide-react";

const mockLeads = [
  { id: 1, name: "Rajesh Kumar", location: "Mumbai, MH", systemSize: "5 kW", status: "new", date: "2024-01-05", phone: "+91 98765 43210" },
  { id: 2, name: "Priya Sharma", location: "Pune, MH", systemSize: "3 kW", status: "contacted", date: "2024-01-04", phone: "+91 87654 32109" },
  { id: 3, name: "Amit Patel", location: "Ahmedabad, GJ", systemSize: "10 kW", status: "in_progress", date: "2024-01-03", phone: "+91 76543 21098" },
  { id: 4, name: "Sneha Reddy", location: "Hyderabad, TS", systemSize: "7 kW", status: "converted", date: "2024-01-02", phone: "+91 65432 10987" },
];

const mockListings = [
  { id: 1, name: "5kW On-Grid Solar System", type: "Complete System", price: "₹2,85,000", status: "active", views: 234 },
  { id: 2, name: "Mono PERC 545W Panel", type: "Solar Panel", price: "₹18,500/panel", status: "active", views: 156 },
  { id: 3, name: "5kW Hybrid Inverter", type: "Inverter", price: "₹65,000", status: "active", views: 89 },
  { id: 4, name: "Annual Maintenance Contract", type: "Service", price: "₹8,000/year", status: "draft", views: 0 },
];

const statusColors: Record<string, string> = {
  new: "bg-blue-100 text-blue-700",
  contacted: "bg-yellow-100 text-yellow-700",
  in_progress: "bg-purple-100 text-purple-700",
  converted: "bg-green-100 text-green-700",
  closed: "bg-gray-100 text-gray-700",
  active: "bg-green-100 text-green-700",
  draft: "bg-gray-100 text-gray-700",
};

const VendorDashboard = () => {
  const [activeTab, setActiveTab] = useState("overview");

  return (
    <div className="min-h-screen bg-muted/30">
      <Navbar />

      <main className="pt-20">
        <div className="container mx-auto px-4 py-8">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-8">
            <div>
              <h1 className="font-display text-2xl md:text-3xl font-bold text-foreground">
                Vendor Dashboard
              </h1>
              <p className="text-muted-foreground mt-1">
                Welcome back, SolarTech Solutions
              </p>
            </div>
            <div className="flex gap-3">
              <Button variant="outline" asChild>
                <Link to="/vendor/settings">
                  <Settings className="w-4 h-4 mr-2" />
                  Settings
                </Link>
              </Button>
              <Button variant="gradient" asChild>
                <Link to="/vendor/listings/new">
                  <Plus className="w-4 h-4 mr-2" />
                  Add Listing
                </Link>
              </Button>
            </div>
          </div>

          {/* Stats Cards */}
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-muted-foreground">Total Leads</p>
                    <p className="text-2xl font-bold text-foreground mt-1">156</p>
                    <p className="text-xs text-solar-green flex items-center mt-1">
                      <ArrowUpRight className="w-3 h-3" /> +12% this month
                    </p>
                  </div>
                  <div className="w-12 h-12 rounded-xl bg-primary/10 flex items-center justify-center">
                    <Users className="w-6 h-6 text-primary" />
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-muted-foreground">Active Listings</p>
                    <p className="text-2xl font-bold text-foreground mt-1">24</p>
                    <p className="text-xs text-muted-foreground mt-1">3 pending review</p>
                  </div>
                  <div className="w-12 h-12 rounded-xl bg-solar-cyan/10 flex items-center justify-center">
                    <Package className="w-6 h-6 text-solar-cyan" />
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-muted-foreground">Profile Views</p>
                    <p className="text-2xl font-bold text-foreground mt-1">1,234</p>
                    <p className="text-xs text-solar-green flex items-center mt-1">
                      <ArrowUpRight className="w-3 h-3" /> +8% this week
                    </p>
                  </div>
                  <div className="w-12 h-12 rounded-xl bg-solar-teal/10 flex items-center justify-center">
                    <Eye className="w-6 h-6 text-solar-teal" />
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-muted-foreground">Conversion Rate</p>
                    <p className="text-2xl font-bold text-foreground mt-1">18.5%</p>
                    <p className="text-xs text-solar-green flex items-center mt-1">
                      <ArrowUpRight className="w-3 h-3" /> +2.3% improvement
                    </p>
                  </div>
                  <div className="w-12 h-12 rounded-xl bg-solar-green/10 flex items-center justify-center">
                    <TrendingUp className="w-6 h-6 text-solar-green" />
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Tabs Content */}
          <Tabs value={activeTab} onValueChange={setActiveTab}>
            <TabsList className="mb-6">
              <TabsTrigger value="overview" className="gap-2">
                <LayoutDashboard className="w-4 h-4" />
                Overview
              </TabsTrigger>
              <TabsTrigger value="leads" className="gap-2">
                <Users className="w-4 h-4" />
                Leads
              </TabsTrigger>
              <TabsTrigger value="listings" className="gap-2">
                <Package className="w-4 h-4" />
                Listings
              </TabsTrigger>
              <TabsTrigger value="analytics" className="gap-2">
                <BarChart3 className="w-4 h-4" />
                Analytics
              </TabsTrigger>
            </TabsList>

            {/* Overview Tab */}
            <TabsContent value="overview">
              <div className="grid lg:grid-cols-2 gap-6">
                {/* Recent Leads */}
                <Card>
                  <CardHeader className="flex flex-row items-center justify-between">
                    <div>
                      <CardTitle>Recent Leads</CardTitle>
                      <CardDescription>Latest enquiries from consumers</CardDescription>
                    </div>
                    <Button variant="ghost" size="sm" asChild>
                      <Link to="#" onClick={() => setActiveTab("leads")}>
                        View All <ChevronRight className="w-4 h-4" />
                      </Link>
                    </Button>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4">
                      {mockLeads.slice(0, 3).map((lead) => (
                        <div key={lead.id} className="flex items-center justify-between p-3 rounded-lg bg-muted/50 hover:bg-muted transition-colors">
                          <div className="flex items-center gap-3">
                            <div className="w-10 h-10 rounded-full bg-primary/10 flex items-center justify-center">
                              <span className="text-sm font-medium text-primary">
                                {lead.name.split(" ").map((n) => n[0]).join("")}
                              </span>
                            </div>
                            <div>
                              <p className="font-medium text-foreground">{lead.name}</p>
                              <p className="text-sm text-muted-foreground flex items-center gap-1">
                                <MapPin className="w-3 h-3" /> {lead.location} • {lead.systemSize}
                              </p>
                            </div>
                          </div>
                          <Badge className={statusColors[lead.status]}>
                            {lead.status.replace("_", " ")}
                          </Badge>
                        </div>
                      ))}
                    </div>
                  </CardContent>
                </Card>

                {/* Quick Actions */}
                <Card>
                  <CardHeader>
                    <CardTitle>Quick Actions</CardTitle>
                    <CardDescription>Common tasks and shortcuts</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="grid grid-cols-2 gap-3">
                      <Button variant="outline" className="h-auto py-4 flex-col gap-2" asChild>
                        <Link to="/vendor/listings/new">
                          <Sun className="w-5 h-5 text-primary" />
                          <span className="text-sm">Add Solar System</span>
                        </Link>
                      </Button>
                      <Button variant="outline" className="h-auto py-4 flex-col gap-2" asChild>
                        <Link to="/vendor/listings/new">
                          <Zap className="w-5 h-5 text-solar-cyan" />
                          <span className="text-sm">Add Inverter</span>
                        </Link>
                      </Button>
                      <Button variant="outline" className="h-auto py-4 flex-col gap-2" asChild>
                        <Link to="/vendor/listings/new">
                          <Battery className="w-5 h-5 text-solar-teal" />
                          <span className="text-sm">Add Battery</span>
                        </Link>
                      </Button>
                      <Button variant="outline" className="h-auto py-4 flex-col gap-2" asChild>
                        <Link to="/vendor/listings/new">
                          <Wrench className="w-5 h-5 text-solar-green" />
                          <span className="text-sm">Add Service</span>
                        </Link>
                      </Button>
                    </div>

                    <div className="mt-6 p-4 rounded-xl bg-gradient-to-br from-primary/10 to-solar-cyan/10 border border-primary/20">
                      <div className="flex items-center gap-3">
                        <div className="w-10 h-10 rounded-full bg-primary flex items-center justify-center">
                          <Star className="w-5 h-5 text-primary-foreground" />
                        </div>
                        <div>
                          <p className="font-medium text-foreground">Boost Your Profile</p>
                          <p className="text-sm text-muted-foreground">Get featured and reach more customers</p>
                        </div>
                      </div>
                      <Button variant="gradient" size="sm" className="mt-4 w-full">
                        Upgrade Now
                      </Button>
                    </div>
                  </CardContent>
                </Card>
              </div>
            </TabsContent>

            {/* Leads Tab */}
            <TabsContent value="leads">
              <Card>
                <CardHeader>
                  <CardTitle>All Leads</CardTitle>
                  <CardDescription>Manage and track your customer enquiries</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {mockLeads.map((lead) => (
                      <div key={lead.id} className="flex flex-col sm:flex-row sm:items-center justify-between p-4 rounded-xl border bg-card hover:shadow-md transition-shadow gap-4">
                        <div className="flex items-center gap-4">
                          <div className="w-12 h-12 rounded-full bg-primary/10 flex items-center justify-center shrink-0">
                            <span className="font-medium text-primary">
                              {lead.name.split(" ").map((n) => n[0]).join("")}
                            </span>
                          </div>
                          <div>
                            <p className="font-medium text-foreground">{lead.name}</p>
                            <div className="flex flex-wrap gap-x-4 gap-y-1 text-sm text-muted-foreground mt-1">
                              <span className="flex items-center gap-1"><MapPin className="w-3 h-3" /> {lead.location}</span>
                              <span className="flex items-center gap-1"><Zap className="w-3 h-3" /> {lead.systemSize}</span>
                              <span className="flex items-center gap-1"><Calendar className="w-3 h-3" /> {lead.date}</span>
                            </div>
                          </div>
                        </div>
                        <div className="flex items-center gap-3 ml-16 sm:ml-0">
                          <Badge className={statusColors[lead.status]}>
                            {lead.status.replace("_", " ")}
                          </Badge>
                          <Button variant="outline" size="sm">
                            <Phone className="w-4 h-4 mr-1" /> Contact
                          </Button>
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            </TabsContent>

            {/* Listings Tab */}
            <TabsContent value="listings">
              <Card>
                <CardHeader className="flex flex-row items-center justify-between">
                  <div>
                    <CardTitle>Your Listings</CardTitle>
                    <CardDescription>Products and services you offer</CardDescription>
                  </div>
                  <Button variant="gradient" asChild>
                    <Link to="/vendor/listings/new">
                      <Plus className="w-4 h-4 mr-2" /> Add New
                    </Link>
                  </Button>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {mockListings.map((listing) => (
                      <div key={listing.id} className="flex flex-col sm:flex-row sm:items-center justify-between p-4 rounded-xl border bg-card hover:shadow-md transition-shadow gap-4">
                        <div className="flex items-center gap-4">
                          <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-primary/20 to-solar-cyan/20 flex items-center justify-center shrink-0">
                            <Sun className="w-6 h-6 text-primary" />
                          </div>
                          <div>
                            <p className="font-medium text-foreground">{listing.name}</p>
                            <div className="flex flex-wrap gap-x-4 gap-y-1 text-sm text-muted-foreground mt-1">
                              <span>{listing.type}</span>
                              <span className="font-medium text-foreground">{listing.price}</span>
                            </div>
                          </div>
                        </div>
                        <div className="flex items-center gap-4 ml-16 sm:ml-0">
                          <span className="text-sm text-muted-foreground flex items-center gap-1">
                            <Eye className="w-4 h-4" /> {listing.views} views
                          </span>
                          <Badge className={statusColors[listing.status]}>
                            {listing.status}
                          </Badge>
                          <Button variant="outline" size="sm">Edit</Button>
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            </TabsContent>

            {/* Analytics Tab */}
            <TabsContent value="analytics">
              <Card>
                <CardHeader>
                  <CardTitle>Performance Analytics</CardTitle>
                  <CardDescription>Track your growth and engagement metrics</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="grid md:grid-cols-3 gap-6">
                    <div className="p-6 rounded-xl bg-muted/50 text-center">
                      <p className="text-3xl font-bold text-foreground">2,456</p>
                      <p className="text-sm text-muted-foreground mt-1">Total Impressions</p>
                    </div>
                    <div className="p-6 rounded-xl bg-muted/50 text-center">
                      <p className="text-3xl font-bold text-foreground">342</p>
                      <p className="text-sm text-muted-foreground mt-1">Profile Clicks</p>
                    </div>
                    <div className="p-6 rounded-xl bg-muted/50 text-center">
                      <p className="text-3xl font-bold text-foreground">13.9%</p>
                      <p className="text-sm text-muted-foreground mt-1">Click-through Rate</p>
                    </div>
                  </div>

                  <div className="mt-8 p-8 rounded-xl border border-dashed flex flex-col items-center justify-center text-center">
                    <BarChart3 className="w-12 h-12 text-muted-foreground mb-4" />
                    <p className="font-medium text-foreground">Detailed Analytics Coming Soon</p>
                    <p className="text-sm text-muted-foreground mt-1">
                      Charts and insights will be available here
                    </p>
                  </div>
                </CardContent>
              </Card>
            </TabsContent>
          </Tabs>
        </div>
      </main>
    </div>
  );
};

export default VendorDashboard;
