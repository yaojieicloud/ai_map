# ValueRendererFactoryGetCachingBehaviorCore Method

| ValueRendererFactoryGetCachingBehaviorCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to specify a caching behavior.

            This method is only called if the factory supports create renderer without

            parameters.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ValueRendererFactory Class](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[ValueRendererFactorySupportsCreateRendererCore](P_Spotfire_Dxp_Application_Extension_ValueRendererFactory_SupportsCreateRendererCore.md)