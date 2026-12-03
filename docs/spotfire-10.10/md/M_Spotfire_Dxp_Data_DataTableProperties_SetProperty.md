# DataTablePropertiesSetProperty Method

| DataTablePropertiesSetProperty Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Set a table property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetProperty( string name, Object value )
```

##### Parameters
nameType:SystemStringThe name of the table property.valueType:SystemObjectThe value of the table property.
## Remarks

---
The property has to be defined in the[DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)and the value has to be of the 

            same type as defined in the registry.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableProperties Class](T_Spotfire_Dxp_Data_DataTableProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)