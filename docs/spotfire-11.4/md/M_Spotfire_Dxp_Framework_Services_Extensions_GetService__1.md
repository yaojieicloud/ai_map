# ExtensionsGetServiceTService Method

| ExtensionsGetServiceTService Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Convenience generic extension method that callsGetService(Type)and casts the result.Namespace:[Spotfire.Dxp.Framework.Services](N_Spotfire_Dxp_Framework_Services.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Extensions Class](T_Spotfire_Dxp_Framework_Services_Extensions.md)[Spotfire.Dxp.Framework.Services Namespace](N_Spotfire_Dxp_Framework_Services.md)