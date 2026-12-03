# DataPropertyRegistryGetProperty Method

| DataPropertyRegistryGetProperty Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the property with the given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataProperty GetProperty( DataPropertyClass propertyClass, string propertyName )
```

##### Parameters
propertyClassType:[Spotfire.Dxp.DataDataPropertyClass](T_Spotfire_Dxp_Data_DataPropertyClass.md)The property class to find the property

            in.propertyNameType:SystemStringThe property name to get.
##### Return Value
Type:[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)The property with the given name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| KeyNotFoundException | Thrown if the property could not be found. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataPropertyRegistry Class](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)