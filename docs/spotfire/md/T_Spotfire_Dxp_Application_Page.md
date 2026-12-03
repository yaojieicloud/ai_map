# Page Class

| Page Class | Spotfire 15.1 API Reference |
| --- | --- |
A page contains[visuals](T_Spotfire_Dxp_Application_Visual.md)and[panels](T_Spotfire_Dxp_Application_Panel.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.ApplicationPageNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ToolContextAttribute] [PersistenceVersionAttribute(43, 0)] public sealed class Page : DocumentNode, IServiceProvider
```

The Page type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ActiveDataTableReference](P_Spotfire_Dxp_Application_Page_ActiveDataTableReference.md) | Gets the active DataTable. That is, the active DataTable of the active Visual, if there is any. May return null. |
|   | [ActiveFilteringSelectionReference](P_Spotfire_Dxp_Application_Page_ActiveFilteringSelectionReference.md) | Gets the active filter. That is, the active filtering of the active page if there is any. May return null. |
|   | [ActiveMarkingSelectionReference](P_Spotfire_Dxp_Application_Page_ActiveMarkingSelectionReference.md) | Gets the active marking. That is, the active marking of the active Visual, if there is any. May return null. |
|   | [ActiveVisualReference](P_Spotfire_Dxp_Application_Page_ActiveVisualReference.md) | Gets or sets the active Visual. That is, the active Visual of the active Page, if there is any. May return null. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CustomNodes](P_Spotfire_Dxp_Application_Page_CustomNodes.md) | Gets the collection of custom nodes associated with this page. |
|   | [DetailsOnDemandPanel](P_Spotfire_Dxp_Application_Page_DetailsOnDemandPanel.md) | Gets the details on demand panel for this Page. |
|   | [FilterPanel](P_Spotfire_Dxp_Application_Page_FilterPanel.md) | Gets the filter panel for this Page. |
|   | [HasMinimumHeight](P_Spotfire_Dxp_Application_Page_HasMinimumHeight.md) | Gets or sets a value indicating whether a minimum height has been set for the page. |
|   | [HasMinimumWidth](P_Spotfire_Dxp_Application_Page_HasMinimumWidth.md) | Gets or sets a value indicating whether a minimum width has been set for the page. |
|   | [Id](P_Spotfire_Dxp_Application_Page_Id.md) | Gets the unique id for this instance. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [MinimumHeight](P_Spotfire_Dxp_Application_Page_MinimumHeight.md) | Gets or sets the minimum height of the page. This is used if HasMinimumHeight is set to true. |
|   | [MinimumWidth](P_Spotfire_Dxp_Application_Page_MinimumWidth.md) | Gets or sets the minimum width of the page. This is used if HasMinimumWidth is set to true. |
|   | [Panels](P_Spotfire_Dxp_Application_Page_Panels.md) | Gets the Panel collection for the Page. |
|   | [ShowActiveVisualMaximized](P_Spotfire_Dxp_Application_Page_ShowActiveVisualMaximized.md) | Gets or sets a value indicating whether to show the active visual maximized. |
|   | [Title](P_Spotfire_Dxp_Application_Page_Title.md) | Gets or sets the page title. If set to a title that is not unique, the provided title will be modified in such a way that it becomes unique. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Visible](P_Spotfire_Dxp_Application_Page_Visible.md) | Gets or sets a value indicating whether this Page is visible. |
|   | [Visuals](P_Spotfire_Dxp_Application_Page_Visuals.md) | Gets the collection of Visual objects on this Page. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ApplyLayout(LayoutDefinition)](M_Spotfire_Dxp_Application_Page_ApplyLayout.md) | Applies the supplied LayoutDefinition to the Visuals in this Page. |
|   | [ApplyLayout(TileMode)](M_Spotfire_Dxp_Application_Page_ApplyLayout_1.md) | Applies the supplied TileMode to the Page. |
|   | [AutoConfigure](M_Spotfire_Dxp_Application_Page_AutoConfigure.md) | Configures this page in a default way. |
|   | [AutoConfigure(Page)](M_Spotfire_Dxp_Application_Page_AutoConfigure_1.md) | Configures this page using settings from the specified source page. |
|   | [Duplicate](M_Spotfire_Dxp_Application_Page_Duplicate.md) | Obsolete.Returns a copy of this Page intended to be attached immediately. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [GetVisualBounds(Visual)](M_Spotfire_Dxp_Application_Page_GetVisualBounds.md) | Gets the bounds of a visual in the user interface. |
|   | [GetVisualBounds(Visual, Rectangle)](M_Spotfire_Dxp_Application_Page_GetVisualBounds_1.md) | Gets the bounds of a visual given a rectangle defining a visualization area. |
|   | [GetVisualizationAreaSize](M_Spotfire_Dxp_Application_Page_GetVisualizationAreaSize.md) | Gets the size of the visualization area in the user interface. |
|   | [RenderAsync](M_Spotfire_Dxp_Application_Page_RenderAsync.md) | Renders the page asynchronously to a PNG image with the specified settings. |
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
The visuals are displayed in the[visualization area](M_Spotfire_Dxp_Application_Page_GetVisualizationAreaSize.md)at the center of the page. The panels are docked to the sides around the visualization area.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)