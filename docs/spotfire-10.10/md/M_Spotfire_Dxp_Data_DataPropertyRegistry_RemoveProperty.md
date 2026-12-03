# DataPropertyRegistryRemoveProperty Method (DataPropertyClass, DataProperty)

| DataPropertyRegistryRemoveProperty Method (DataPropertyClass, DataProperty) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes a custom property from the registry.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void RemoveProperty( DataPropertyClass propertyClass, DataProperty dataProperty )
```

##### Parameters
propertyClassType:[Spotfire.Dxp.DataDataPropertyClass](T_Spotfire_Dxp_Data_DataPropertyClass.md)The property class that this property

            is part of.dataPropertyType:[Spotfire.Dxp.DataDataProperty](T_Spotfire_Dxp_Data_DataProperty.md)The property to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| KeyNotFoundException | Thrown if the property does not exist in the collection. |
| InvalidOperationException | Thrown if the property is a standard property and cannot be removed. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataPropertyRegistry Class](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)RemoveProperty Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)