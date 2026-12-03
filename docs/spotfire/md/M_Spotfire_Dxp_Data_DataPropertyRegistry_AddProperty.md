# DataPropertyRegistryAddProperty Method

| DataPropertyRegistryAddProperty Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddProperty( DataPropertyClass propertyClass, DataProperty dataProperty )
```

##### Parameters
propertyClassType:[Spotfire.Dxp.DataDataPropertyClass](T_Spotfire_Dxp_Data_DataPropertyClass.md)The property class that this property

            is part of.dataPropertyType:[Spotfire.Dxp.DataDataProperty](T_Spotfire_Dxp_Data_DataProperty.md)The property to add.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown the property is not valid or a property with the same name already exists. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataPropertyRegistry Class](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)