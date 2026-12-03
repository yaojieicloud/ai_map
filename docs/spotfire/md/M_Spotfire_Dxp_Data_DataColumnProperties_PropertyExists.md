# DataColumnPropertiesPropertyExists Method

| DataColumnPropertiesPropertyExists Method | Spotfire 15.1 API Reference |
| --- | --- |
Checks if a property with a given name exists.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool PropertyExists( string name )
```

##### Parameters
nameType:SystemStringThe name of the property.
##### Return Value
Type:Booleantrueif the property exists; otherwise,false.
## Remarks

---
The property value may still be undefined even if it exists.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)