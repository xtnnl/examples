var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();
app.UseStaticFiles();
app.MapGet("/counter", () => Results.Text("counter " + (Environment.GetEnvironmentVariable("DEMO_LABEL") ?? "direct") + "\n"));
app.Run();
