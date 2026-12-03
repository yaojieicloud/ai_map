# DataColumnPropertiesPropertyExists Method

| DataColumnPropertiesPropertyExists Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Checks if a property with a given name exists.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)