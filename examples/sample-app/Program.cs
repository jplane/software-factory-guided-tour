using System.Net;
using System.Runtime.InteropServices;
using System.Text.RegularExpressions;

var builder = WebApplication.CreateBuilder(args);
builder.Logging.ClearProviders();
builder.Logging.AddSimpleConsole(options =>
{
    options.TimestampFormat = "yyyy-MM-ddTHH:mm:ss.fffZ ";
    options.UseUtcTimestamp = true;
});
var portValue = Environment.GetEnvironmentVariable("LAB_PORT") ?? "8765";
if (!int.TryParse(portValue, out var port) || port is < 1 or > 65535)
{
    throw new InvalidOperationException("LAB_PORT must be between 1 and 65535.");
}
var bindAddress = Environment.GetEnvironmentVariable("LAB_BIND") ?? "127.0.0.1";
if (bindAddress is not ("127.0.0.1" or "0.0.0.0"))
{
    throw new InvalidOperationException("LAB_BIND must be 127.0.0.1 or 0.0.0.0.");
}
builder.WebHost.UseUrls($"http://{bindAddress}:{port}");
var revision = Environment.GetEnvironmentVariable("LAB_REVISION");
if (revision is null || !Regex.IsMatch(revision, @"\A(?:[0-9a-f]{40}|[0-9a-f]{64})\z"))
{
    throw new InvalidOperationException("LAB_REVISION must be a full lowercase Git commit SHA.");
}

var app = builder.Build();
app.Logger.LogInformation("Starting revision {Revision} on {Framework}", revision, RuntimeInformation.FrameworkDescription);

app.MapGet("/lab-probe", (ILogger<Program> logger) =>
{
    logger.LogWarning("Synthetic lab probe returned 503 for revision {Revision}", revision);
    return Results.Json(new { probe = "factory-lab", status = "unavailable", revision }, statusCode: 503);
});

app.MapGet("/greet", async (HttpContext context) =>
{
    var name = context.Request.Query["name"].ToString();
    context.Response.ContentType = "text/html; charset=utf-8";
    await context.Response.WriteAsync("Hello, " + WebUtility.HtmlEncode(name));
});

app.Run();
