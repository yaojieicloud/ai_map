# AddInPropertyRegistrarRegister Method

| AddInPropertyRegistrarRegister Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Register a new property, this will be added as a[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)in the[DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register( CustomTypeIdentifier typeId, DataPropertyClass propertyClass, Object defaultValue, DataType valueType, DataPropertyAttributes attributes )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)The data property type identifier.propertyClassType:[Spotfire.Dxp.DataDataPropertyClass](T_Spotfire_Dxp_Data_DataPropertyClass.md)The property class, if this should be a table, analysis or column property.defaultValueType:SystemObjectThe default value for the property, may be null.valueTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The data type of the property value.attributesType:[Spotfire.Dxp.DataDataPropertyAttributes](T_Spotfire_Dxp_Data_DataPropertyAttributes.md)The attributes for property.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInPropertyRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PropertyRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)