# ScriptManager Class

| ScriptManager Class | Spotfire 15.1 API Reference |
| --- | --- |
Manages the scripts in a document. There is one instance of the ScriptManager in each document and 

            it is owned by the Document.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.ScriptingScriptManagerNamespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(13, 0)] public sealed class ScriptManager : DocumentNode
```

The ScriptManager type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddScriptDefinition](M_Spotfire_Dxp_Application_Scripting_ScriptManager_AddScriptDefinition.md) | Adds a Script Definition to the ScriptManager. |
|   | [ExecuteScript(String, IDictionaryString, Object)](M_Spotfire_Dxp_Application_Scripting_ScriptManager_ExecuteScript_4.md) | Obsolete.Executes the specified script. |
|   | [ExecuteScript(ScriptDefinition, IDictionaryString, Object)](M_Spotfire_Dxp_Application_Scripting_ScriptManager_ExecuteScript.md) | Executes the specified script. |
|   | [ExecuteScript(String, ScriptLanguage, IDictionaryString, Object)](M_Spotfire_Dxp_Application_Scripting_ScriptManager_ExecuteScript_1.md) | Executes the specified script. |
|   | [ExecuteScript(String, IDictionaryString, Object, Stream)](M_Spotfire_Dxp_Application_Scripting_ScriptManager_ExecuteScript_5.md) | Obsolete.Executes the specified script. |
|   | [ExecuteScript(String, ScriptLanguage, IDictionaryString, Object, Stream)](M_Spotfire_Dxp_Application_Scripting_ScriptManager_ExecuteScript_2.md) | Executes the specified script. |
|   | [ExecuteScript(String, ScriptLanguage, IDictionaryString, Object, Stream, Boolean)](M_Spotfire_Dxp_Application_Scripting_ScriptManager_ExecuteScript_3.md) | Executes the specified script. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetAllScriptsWithName](M_Spotfire_Dxp_Application_Scripting_ScriptManager_GetAllScriptsWithName.md) | Get all scripts with the specified name. Utility method to assist with cleanup of redundant scripts. Use this method to get all scripts with the same name; Then compare the scripts for equivalence with IsEquivalentTo(ScriptDefinition) |
|   | [GetScripts](M_Spotfire_Dxp_Application_Scripting_ScriptManager_GetScripts.md) | Gets an enumeration of the scripts stored in this script manager. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove](M_Spotfire_Dxp_Application_Scripting_ScriptManager_Remove.md) | Removes a ScriptDefinition object from the ScriptManager. Warning - if the script is an IronPython script, and is tied to action control(s), the action control(s) will need to be manually reconfigured in Spotfire. |
|   | [Replace](M_Spotfire_Dxp_Application_Scripting_ScriptManager_Replace.md) | Replaces an existing ScriptDefinition with another. Warning: replacing with a ScriptDefinition where the parameters are different will disable any actions that execute this ScriptDefinition. If the parameters are named the same and have the same types, no actions will be disabled or modified. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetScript](M_Spotfire_Dxp_Application_Scripting_ScriptManager_TryGetScript.md) | Tries to get a script with the specified scriptName. |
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
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)