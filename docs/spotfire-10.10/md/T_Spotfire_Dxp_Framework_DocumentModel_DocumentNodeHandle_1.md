# DocumentNodeHandleT Class

| DocumentNodeHandleT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A typed handle to a document node of typeT.
## Inheritance Hierarchy

---
SystemObjectNodeHandle[Spotfire.Dxp.Framework.DocumentModelDocumentNodeHandle](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeHandle.md)Spotfire.Dxp.Framework.DocumentModelDocumentNodeHandleTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[NotPersistedAttribute] public sealed class DocumentNodeHandle<T> : DocumentNodeHandle where T : DocumentNode
```

##### Type Parameters
TThe type of the document node to which this handle refers.
The DocumentNodeHandleT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DocumentNodeHandleT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeHandle_1__ctor.md) | Initializes a new instance of the DocumentNodeHandleT class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Node](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeHandle_1_Node.md) | Gets the document node that is referred to by the handle. Returns null if the document node has been detached. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
This class can be used to create a handle to a document node. The document node

            itself can be retrieved from the handle if it is still attached.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)