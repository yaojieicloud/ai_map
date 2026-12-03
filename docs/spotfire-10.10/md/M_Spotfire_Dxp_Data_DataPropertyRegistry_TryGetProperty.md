# DataPropertyRegistryTryGetProperty Method

| DataPropertyRegistryTryGetProperty Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get a property with a given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataPropertyRegistry Class](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)