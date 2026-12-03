# DataPropertyRegistryGetProperty Method

| DataPropertyRegistryGetProperty Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the property with the given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataPropertyRegistry Class](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)