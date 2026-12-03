# DocumentNodeCreateReadOnlyPropertyT Method

| DocumentNodeCreateReadOnlyPropertyT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a read-only property of typeTand assigns it to the specifiedfield.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void CreateReadOnlyProperty<T>( PropertyName propertyName, T value, out T field )
```

##### Parameters
propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md).valueType:TThe value assigned to the property.fieldType:TThe field that the property value will be assigned to. This shall be areadonlyfield.
##### Type Parameters
TThe type of the property.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)