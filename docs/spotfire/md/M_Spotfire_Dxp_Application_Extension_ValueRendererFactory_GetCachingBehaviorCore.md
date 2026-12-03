# ValueRendererFactoryGetCachingBehaviorCore Method

| ValueRendererFactoryGetCachingBehaviorCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to specify a caching behavior.

            This method is only called if the factory supports create renderer without

            parameters.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual CachingBehavior GetCachingBehaviorCore()
```

##### Return Value
Type:[CachingBehavior](T_Spotfire_Dxp_Framework_Threading_CachingBehavior.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ValueRendererFactory Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[ValueRendererFactorySupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md)