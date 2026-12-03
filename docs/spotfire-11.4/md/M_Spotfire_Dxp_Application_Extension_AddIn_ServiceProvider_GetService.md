# AddInServiceProviderGetService Method (Type)

| AddInServiceProviderGetService Method (Type) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the service object of the specified type, ornullif no

            such service is available.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Object GetService( Type serviceType )
```

##### Parameters
serviceTypeType:SystemTypeA type object that specifies the type of service object to get.
##### Return Value
Type:ObjectThe service instance, which is an object of type serviceType.-or-null if there is no service object of type serviceType available.
##### Implements
IServiceProviderGetService(Type)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInServiceProvider Class](T_Spotfire_Dxp_Application_Extension_AddIn_ServiceProvider.md)GetService Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)