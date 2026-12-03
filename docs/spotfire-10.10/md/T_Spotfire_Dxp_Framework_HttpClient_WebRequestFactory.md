# WebRequestFactory Class

| WebRequestFactory Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Defines an API for creating web requests and controlling the behavior ofCreate(Uri).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.HttpClientWebRequestFactoryNamespace:[Spotfire.Dxp.Framework.HttpClient](N_Spotfire_Dxp_Framework_HttpClient.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use WebRequest.CreateHttp or WebRequest.CreateDefault to create requests.")] public static class WebRequestFactory
```

The WebRequestFactory type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateHttpWebRequest](M_Spotfire_Dxp_Framework_HttpClient_WebRequestFactory_CreateHttpWebRequest.md) | Obsolete.Creates a HttpWebRequest using the standard .NET HTTP client. |
|   | [CreateSpotfireWebRequest](M_Spotfire_Dxp_Framework_HttpClient_WebRequestFactory_CreateSpotfireWebRequest.md) | Obsolete.Creates a WebRequest using the internal Spotfire HTTP client. |
|   | [RegisterSpotfireHost](M_Spotfire_Dxp_Framework_HttpClient_WebRequestFactory_RegisterSpotfireHost.md) | Obsolete.Registers the host part of the uri so that subsequent usage of the same host via Create(Uri) is done through the internal Spotfire client. |
Top
## Version Information

---

##### 
Supported in: 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.HttpClient Namespace](N_Spotfire_Dxp_Framework_HttpClient.md)