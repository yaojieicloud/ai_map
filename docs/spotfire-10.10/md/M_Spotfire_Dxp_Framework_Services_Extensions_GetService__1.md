# ExtensionsGetServiceTService Method

| ExtensionsGetServiceTService Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Convenience generic extension method that callsGetService(Type)and casts the result.Namespace:[Spotfire.Dxp.Framework.Services](N_Spotfire_Dxp_Framework_Services.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static TService GetService<TService>( this IServiceProvider provider ) where TService : class
```

##### Parameters
providerType:SystemIServiceProviderThe service provider instance.
##### Type Parameters
TServiceThe type of service object to get.
##### Return Value
Type:TServiceA service object of typeTService-or- null if there is no service object of typeTService.
##### Usage Note
In Visual Basic and C#, you can call this method as an instance method on any object of typeIServiceProvider. When you use instance method syntax to call this method, omit the first parameter. For more information, seeExtension Methods (Visual Basic)orExtension Methods (C# Programming Guide).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Extensions Class](T_Spotfire_Dxp_Framework_Services_Extensions.md)[Spotfire.Dxp.Framework.Services Namespace](N_Spotfire_Dxp_Framework_Services.md)