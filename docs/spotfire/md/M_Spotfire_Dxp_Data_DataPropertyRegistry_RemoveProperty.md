# DataPropertyRegistryRemoveProperty Method (DataPropertyClass, DataProperty)

| DataPropertyRegistryRemoveProperty Method (DataPropertyClass, DataProperty) | Spotfire 15.1 API Reference |
| --- | --- |
Removes a custom property from the registry.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataPropertyRegistry Class](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)RemoveProperty Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)