# TypeIdentifier Class

| TypeIdentifier Class | Spotfire 15.1 API Reference |
| --- | --- |
An instance of this class identifies a document node type.

            The identifier is valid between Spotfire versions, whereas the actualTypeof the node might change.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.DocumentModelTypeIdentifier[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public class TypeIdentifier : ISerializable
```

The TypeIdentifier type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_Description.md) | Gets the description. Typically on the form "The 'My Component' is a [description of MyComponent]. It is a part of the 'My Components' add-in that can be downloaded from http://www.mycomponents.com.". |
|   | [DisplayName](P_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_DisplayName.md) | Gets the human readable name. Typically on the form "My Component". |
|   | [Name](P_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_Name.md) | Gets the name. Typically on the form "MyCompany.MyComponent". |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
Top
## Operators

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equality](M_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_op_Equality.md) | Equality operator. |
|   | [Inequality](M_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_op_Inequality.md) | Inequal operator. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)