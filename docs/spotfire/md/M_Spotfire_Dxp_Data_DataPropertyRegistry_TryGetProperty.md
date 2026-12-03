# DataPropertyRegistryTryGetProperty Method

| DataPropertyRegistryTryGetProperty Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get a property with a given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetProperty( DataPropertyClass propertyClass, string propertyName, out DataProperty property )
```

##### Parameters
propertyClassType:[Spotfire.Dxp.DataDataPropertyClass](T_Spotfire_Dxp_Data_DataPropertyClass.md)The property class to search in.propertyNameType:SystemStringThe property name of the property to find.propertyType:[Spotfire.Dxp.DataDataProperty](T_Spotfire_Dxp_Data_DataProperty.md)This argument will be set to the property

            if it was found, it will be set to null otherwise.
##### Return Value
Type:BooleanTrue if the property was found, false otherwise.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataPropertyRegistry Class](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)