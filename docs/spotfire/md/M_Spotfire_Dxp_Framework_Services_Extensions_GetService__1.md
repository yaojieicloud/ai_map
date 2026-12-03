# ExtensionsGetServiceTService Method

| ExtensionsGetServiceTService Method | Spotfire 15.1 API Reference |
| --- | --- |
Convenience generic extension method that callsGetService(Type)and casts the result.Namespace:[Spotfire.Dxp.Framework.Services](N_Spotfire_Dxp_Framework_Services.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Extensions Class](T_Spotfire_Dxp_Framework_Services_Extensions.md)[Spotfire.Dxp.Framework.Services Namespace](N_Spotfire_Dxp_Framework_Services.md)