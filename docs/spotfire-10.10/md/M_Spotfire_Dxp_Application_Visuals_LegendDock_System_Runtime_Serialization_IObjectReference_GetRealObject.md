# LegendDockIObjectReferenceGetRealObject Method

| LegendDockIObjectReferenceGetRealObject Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Returns the real object that should be deserialized, 

            rather than the object that the serialized stream specifies.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LegendDock Class](T_Spotfire_Dxp_Application_Visuals_LegendDock.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)