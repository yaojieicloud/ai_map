# CustomAggregationMethodSpecifyColumnPropertiesUsedCore Method

| CustomAggregationMethodSpecifyColumnPropertiesUsedCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to specify which column properties the custom method uses.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomAggregationMethod Class](T_Spotfire_Dxp_Application_Extension_CustomAggregationMethod.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)