# CustomAggregationMethodSpecifyColumnPropertiesUsedCore Method

| CustomAggregationMethodSpecifyColumnPropertiesUsedCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to specify which column properties the custom method uses.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomAggregationMethod Class](T_Spotfire_Dxp_Application_Extension_CustomAggregationMethod.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)