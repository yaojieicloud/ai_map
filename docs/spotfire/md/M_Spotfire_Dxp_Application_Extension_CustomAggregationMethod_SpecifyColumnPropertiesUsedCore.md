# CustomAggregationMethodSpecifyColumnPropertiesUsedCore Method

| CustomAggregationMethodSpecifyColumnPropertiesUsedCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to specify which column properties the custom method uses.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void SpecifyColumnPropertiesUsedCore( IList<string> usedProperties )
```

##### Parameters
usedPropertiesType:System.Collections.GenericIListStringThe list of properties to fill in.
## Remarks

---
The default behavior is to add[Formatter](F_Spotfire_Dxp_Data_DataColumnProperties_DefaultProperties_Formatter.md)and[Comparer](F_Spotfire_Dxp_Data_DataColumnProperties_DefaultProperties_Comparer.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomAggregationMethod Class](T_Spotfire_Dxp_Application_Extension_CustomAggregationMethod.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)