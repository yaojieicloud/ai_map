# HorizontalLegendDockIObjectReferenceGetRealObject Method

| HorizontalLegendDockIObjectReferenceGetRealObject Method | Spotfire 15.1 API Reference |
| --- | --- |
Returns the real object that should be deserialized, 

            rather than the object that the serialized stream specifies.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
Object IObjectReference.GetRealObject( StreamingContext context )
```

##### Parameters
contextType:System.Runtime.SerializationStreamingContextTheStreamingContextfrom which the 

            current object is deserialized.
##### Return Value
Type:ObjectReturns the actual object that is put into the graph.
##### Implements
IObjectReferenceGetRealObject(StreamingContext)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[HorizontalLegendDock Class](T_Spotfire_Dxp_Application_Visuals_HorizontalLegendDock.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)