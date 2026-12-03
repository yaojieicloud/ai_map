# DocumentNodeHandleT Class

| DocumentNodeHandleT Class | Spotfire 15.1 API Reference |
| --- | --- |
A typed handle to a document node of typeT.
## Inheritance Hierarchy

---
SystemObjectNodeHandle[Spotfire.Dxp.Framework.DocumentModelDocumentNodeHandle](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeHandle.md)Spotfire.Dxp.Framework.DocumentModelDocumentNodeHandleTNamespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | [Node](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeHandle_1_Node.md) | Gets the document node that is referred to by the handle. Returns null if the document node has been detached, or if the document node was created in a newer generation than the generation of the calling thread. |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)