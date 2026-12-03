# DataTablePropertiesSetProperty Method

| DataTablePropertiesSetProperty Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Set a table property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableProperties Class](T_Spotfire_Dxp_Data_DataTableProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)