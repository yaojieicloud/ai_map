# ReferenceLineCollectionRemove Method

| ReferenceLineCollectionRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Removes the first occurrence of the given item from this collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use FittingModels instead.")] public bool Remove( ReferenceLine item )
```

##### Parameters
itemType:[Spotfire.Dxp.Application.VisualsReferenceLine](T_Spotfire_Dxp_Application_Visuals_ReferenceLine.md)The object to remove.
##### Return Value
Type:Booleantrueifitemwas successfully removed from 

            this collection; otherwise,false. 

            This method also returnsfalseifitemis not found.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[ReferenceLineCollection Class](T_Spotfire_Dxp_Application_Visuals_ReferenceLineCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)