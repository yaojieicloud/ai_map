# DataColumnPropertiesPropertyExists Method

| DataColumnPropertiesPropertyExists Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Checks if a property with a given name exists.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)