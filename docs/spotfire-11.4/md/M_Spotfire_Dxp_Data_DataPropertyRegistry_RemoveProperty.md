# DataPropertyRegistryRemoveProperty Method (DataPropertyClass, DataProperty)

| DataPropertyRegistryRemoveProperty Method (DataPropertyClass, DataProperty) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes a custom property from the registry.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataPropertyRegistry Class](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)RemoveProperty Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)