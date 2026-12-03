# Visual Class

| Visual Class | Spotfire 15.1 API Reference |
| --- | --- |
This class represents either a visualization or a text area.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.ApplicationVisualNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(67, 0)] public sealed class Visual : DocumentNode, IServiceProvider
```

The Visual type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ActionTriggers](P_Spotfire_Dxp_Application_Visual_ActionTriggers.md) | Gets the action triggers of this visual. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CustomNodes](P_Spotfire_Dxp_Application_Visual_CustomNodes.md) | Gets the collection of custom nodes associated with this visual. |
|   | [Id](P_Spotfire_Dxp_Application_Visual_Id.md) | Gets the unique id for this instance. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ShowPlotIssues](P_Spotfire_Dxp_Application_Visual_ShowPlotIssues.md) | Gets or sets a flag indicating whether to show the plot issues or not |
|   | [ShowTitle](P_Spotfire_Dxp_Application_Visual_ShowTitle.md) | Gets or sets a flag indicating whether to show the title or not. |
|   | [ShowTitleExpression](P_Spotfire_Dxp_Application_Visual_ShowTitleExpression.md) | Gets or sets a flag indicating whether to show the title or not. |
|   | [Title](P_Spotfire_Dxp_Application_Visual_Title.md) | Gets or sets the title. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Visual_TypeId.md) | Gets or sets the type identifier for the visual. By setting this property, the visual is converted to the specified type. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ApplyUserPreferences](M_Spotfire_Dxp_Application_Visual_ApplyUserPreferences.md) | Applies user preferences to a newly created visual. |
|   | [AsT](M_Spotfire_Dxp_Application_Visual_As__1.md) | Gets the visual as the specified type. |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Visual_AutoConfigure.md) | Configures a newly created visual with reasonable default values given the current data set. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetRenderTrigger](M_Spotfire_Dxp_Application_Visual_GetRenderTrigger.md) | Gets a trigger signaling that the visualization has changed and needs to be re-rendered. Note that it does not trigger when highlight changes. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Render](M_Spotfire_Dxp_Application_Visual_Render.md) | Obsolete.Renders the visual to the specified graphics context. |
|   | [RenderAsync](M_Spotfire_Dxp_Application_Visual_RenderAsync.md) | Renders the visual asynchronously to a PNG image with the specified settings. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Extension Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [GetServiceTService](M_Spotfire_Dxp_Framework_Services_Extensions_GetService__1.md) | Convenience generic extension method that calls GetService(Type) and casts the result.(Defined by[Extensions](T_Spotfire_Dxp_Framework_Services_Extensions.md).) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [INodeContextGetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Implements GetAncestorT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextGetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Implements GetServiceT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextIsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Implements IsDescendantOf(DocumentNode).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Implements BeginAggregatedTransaction.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Implements ExecuteInvisibleTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Implements ExecuteInvisibleTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Implements ExecuteStickyTransaction(Guid, Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Implements ExecuteTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Remarks

---
The type is determined by the[TypeId](P_Spotfire_Dxp_Application_Visual_TypeId.md)property, which typically is one of the[VisualTypeIdentifiers](T_Spotfire_Dxp_Application_Visuals_VisualTypeIdentifiers.md).

            By setting the TypeId property, the visual is converted to the new type.

            Since the user can convert any visual at any time via the user interface,

            the TypeId must always be determined before calling[AsT](M_Spotfire_Dxp_Application_Visual_As__1.md)to get the specific 

            visualization (or text area) type. 

            Although the visualization methods and properties are sometimes declared on

            abstract base classes such as[TablePlotBase](T_Spotfire_Dxp_Application_Visuals_TablePlotBase.md)and[TrellisVisualization](T_Spotfire_Dxp_Application_Visuals_TrellisVisualization.md), 

            always use the concrete visualization classes, such as[BarChart](T_Spotfire_Dxp_Application_Visuals_BarChart.md), directly.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)