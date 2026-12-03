# CustomTypeIdentifier Class

| CustomTypeIdentifier Class | Spotfire 15.1 API Reference |
| --- | --- |
An instance of this class identifies a custom extension type.

            The identifier should be valid between versions of the extension, even if the

            actual extension type changes. ACustomTypeIdentifieris created

            by declaring a class that inherits from[CustomTypeIdentifiers](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)Spotfire.Dxp.Application.ExtensionCustomTypeIdentifierNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(68, 0)] public sealed class CustomTypeIdentifier : TypeIdentifier
```

The CustomTypeIdentifier type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_Description.md) | Gets the description. Typically on the form "The 'My Component' is a [description of MyComponent]. It is a part of the 'My Components' add-in that can be downloaded from http://www.mycomponents.com.".(Inherited from[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md).) |
|   | [DisplayName](P_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_DisplayName.md) | Gets the human readable name. Typically on the form "My Component".(Inherited from[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md).) |
|   | [Name](P_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_Name.md) | Gets the name. Typically on the form "MyCompany.MyComponent".(Inherited from[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable.(Inherited from[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifiers](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers.md)